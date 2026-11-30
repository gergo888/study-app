# Development environments

This page compares two independent choices for StudyApp and explains which ones the project uses:

1. **Local or remote development**: where the code you edit lives and where it runs.
2. **One environment or separate development and production environments**: how many copies of the app exist.

Together they give four setups:

| | **One environment** | **Separate dev + prod** |
|---|---|---|
| **Local** (laptop) | The old setup: laptop only, no server. | The classic setup: develop on the laptop, `git push`, deploy to the VPS. |
| **Remote** (VPS) | **The current setup**: edit `/srv/study-app` over SSH; it *is* the live app. | Two checkouts on the VPS (dev and prod). |

## 1. Local vs remote development

In **local development**, the files, terminal, language servers, Claude Code and the app's servers all run on
your laptop. In **remote development**, VS Code still runs on the laptop, but only its window does. Through
Remote-SSH, the files, terminal, extensions (Claude Code included), `pytest`, `npm` and the app itself run on the
VPS. Your laptop is just a screen and keyboard for the server.

| | Local | Remote (VS Code Remote-SSH) |
|---|---|---|
| Where files live | Laptop disk | VPS disk (`/srv/study-app`) |
| Where commands run | Laptop | VPS: `pytest`, `npm`, `manage.py`, Claude Code skills |
| Speed of builds and tests | Laptop CPU and RAM (usually faster) | 2 vCPU, 3.7 GB RAM and 2 GB swap. `npm run build` and PDF imports are slower |
| Network needed to work | No | Yes. Typing stays smooth, but nothing works offline |
| App availability | Only while the laptop is on and the servers are started | Always on. You can study from a phone or any browser |
| Where the data is | Laptop: needs your own backups, lost with the laptop | VPS: nightly `deploy/backup.sh` archives; pull them to the laptop for an offsite copy |
| Claude Code | Uses the laptop's login | Installed and logged in on the VPS; the skills come with the repo |
| Exposure | Nothing reachable from the internet | The app is public behind HTTPS and one password, and SSH is open |
| Setup | Python, Node and the venv on the laptop | The same on the VPS, plus the Remote-SSH extension on the laptop |

What stays the same is the editor, the shortcuts and the Claude Code commands (`/generate-chapter`,
`/find-articles`). Only the machine underneath changes.

## 2. One environment vs separate development and production

An **environment** is one running copy of the app: its code, its configuration and its data.

- **One environment (current).** `/srv/study-app` is the code you edit, the app you study with and your real
  data, all at once. `gunicorn --reload` and `next dev` pick up every save within seconds.
- **Separate dev + prod.**
  - **Production** runs a known-good commit in optimised mode (`next start` after `npm run build`) on the real
    data.
  - **Development** is a second copy with its own data, usually a copy of the real data, where you break
    things freely.
  - A change reaches production only through a deliberate **deploy** step: commit, then pull, build and restart.

| | One environment (current) | Separate dev + prod |
|---|---|---|
| From save to "live" | Seconds, with nothing to do | A deploy step (pull, build, restart; about 1 to 2 minutes) |
| A half-finished change | Is what you study with right now | Only affects dev; prod keeps working |
| A bug that writes bad data | Hits your real progress, XP and review history. You recover from a backup | Hits the dev copy of the data; prod is untouched |
| Syntax error in Python | The API returns errors until you fix it, then reloads by itself | Only dev breaks |
| Compile error in the frontend | The page shows Next's error overlay until you fix it | Only dev breaks |
| Page speed and memory | Dev mode: each page compiles on its first visit, and `next dev` uses about 1 GB more RAM | Prod is pre-built and fast; dev costs resources only while you develop |
| What is exposed publicly | The dev server, including its error overlay and readable frontend source (data stays behind login, and `DEBUG` stays off) | Only the optimised build |
| Testing changes on realistic data | Automatic: it *is* the real data | You copy prod's data to dev now and then |
| Rolling back | `git checkout`/`git revert`, plus a backup archive for data | Redeploy the previous commit; data is unaffected |
| Copies to keep in sync | One: nothing to sync | Two checkouts, two `.env` files, two data folders |
| Generated content (`/generate-chapter`) | Appears in the app immediately | Generate in prod, or commit in dev and then pull and reindex (`reindex_content --all`) in prod |
| Complexity | Lowest | Higher: ports, configs, deploy routine |

### Why StudyApp uses one environment

- There is one user. When something breaks, the only person affected is the one fixing it.
- The data is small and human-readable (Markdown and CSV). It is archived every night, and `deploy/backup.sh`
  takes a snapshot in seconds before a risky change.
- Code and content are in git, so any code change can be undone.
- Content generation writes straight into the app's data (`check_content` reindexes the CSVs). That is
  simplest when only one copy of the data exists.
- `pytest` already runs on temporary folders, never on the real data.

To work safely in this setup, follow the routine in `CLAUDE.md` ("Server"): run `deploy/backup.sh` before
changing code that writes CSV or content, read `journalctl -u study-backend` when the API misbehaves, and commit
working states often.

### When to switch, and how

Consider separating the environments when broken states start getting in the way of studying, when the app gets
other users, or when you make larger refactors of the CSV-writing code. There are two steps, and the first one
can be taken alone:

1. **Faster app, still one copy.** Run `next start` instead of `next dev` (see `deploy/README.md`). Pages are fast
   and nothing dev-only is exposed. Backend edits still go live by themselves, but frontend edits need
   `npm run build` and a restart.
2. **Full split.**
   - Keep `/srv/study-app` as production on a stable branch, with `next start` and the systemd services.
   - Clone a second checkout, for example `/srv/study-app-dev`. Give it its own `backend/.env` with `DATA_ROOT`,
     `CONTENT_ROOT` and `MEDIA_ROOT` pointing at a copy of the data, and `DEBUG=true` (it is served over plain
     http).
   - Run its servers by hand on other ports: `runserver 127.0.0.1:8001`, and
     `BACKEND_URL=http://127.0.0.1:8001 npx next dev -p 3001`.
   - Open the dev app through VS Code's port forwarding (`http://localhost:3001` on the laptop). It needs no
     nginx and is never public.
   - Deploy with `git pull && npm run build && sudo systemctl restart study-frontend` in production.
