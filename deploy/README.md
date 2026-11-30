# Running StudyApp on the VPS

The VPS (`ubuntu@141.95.29.122`, https://vps-3fcea149.vps.ovh.net) is the app's only environment. The checkout
at `/srv/study-app` is the code you edit (VS Code Remote-SSH, Claude Code) **and** the running app with your real
data. There is no separate production copy: saved changes go live within seconds. For how this compares with
local development and with separate dev/prod environments, see [docs/ENVIRONMENTS.md](../docs/ENVIRONMENTS.md).

```
              ┌──────────────── nginx (TLS, :443) ─────────────────┐
  browser ──▶ │  /api/*              → gunicorn --reload :8000      │  study-backend.service
              │  /protected/media/   internal → /srv/study-app/media│
              │  /protected/content/ internal → .../content         │
              │  everything else     → next dev :3000 (hot reload)  │  study-frontend.service
              └─────────────────────────────────────────────────────┘
```

| What | Where |
|---|---|
| Code, `content/`, `data/`, `media/`, `backend/.env` | `/srv/study-app` (owned by `ubuntu`) |
| Backups (nightly 03:30, newest 14 kept) | `/srv/backups/study-app-*.tar.gz` |
| nginx site (installed copy, with certbot's TLS lines) | `/etc/nginx/sites-available/study-app` |
| systemd units (installed copies) | `/etc/systemd/system/study-*.{service,timer}` |

## Day to day

```bash
journalctl -u study-backend -f            # Django errors (DEBUG is off, tracebacks only go here)
journalctl -u study-frontend -f           # Next.js dev server output
sudo systemctl restart study-frontend     # after npm install / next.config.ts changes
deploy/backup.sh                          # extra snapshot before risky changes to CSV-writing code
```

* Python edits and `backend/.env` changes reload gunicorn by themselves (e.g. after `manage.py set_password`).
* `npm run build` (the check from CLAUDE.md) writes to `.next/`, the dev server uses `.next/dev/`: safe to run.
* Don't start `runserver` or `npm run dev` by hand: ports 8000 and 3000 are taken by the services.
* Offsite copy of the backups, from the laptop: `rsync -a ubuntu@141.95.29.122:/srv/backups/ ~/study-app-backups/`

## Rebuilding the server from scratch

1. Packages: `python3-venv nginx certbot python3-certbot-nginx`, Node 24 (NodeSource), a 2 GB swapfile,
   timezone `Europe/Budapest`.
2. Restore `/srv/study-app` (repo + `content/`, `data/`, `media/`, `backend/.env` from a backup archive).
3. `cd backend && python3 -m venv .venv && .venv/bin/pip install -r requirements.txt`;
   `cd frontend && npm ci`.
4. `backend/.env`: `DEBUG=false`, a long `SECRET_KEY`, `ALLOWED_HOSTS=vps-3fcea149.vps.ovh.net,localhost,127.0.0.1`,
   `CSRF_TRUSTED_ORIGINS=https://vps-3fcea149.vps.ovh.net`, `USE_X_ACCEL_REDIRECT=true`,
   `CONTENT_ROOT` / `DATA_ROOT` / `MEDIA_ROOT` = `/srv/study-app/{content,data,media}`; `chmod 600`.
   The session cookie is `Secure` when `DEBUG=false`, so the app only works over HTTPS.
5. `sudo cp deploy/systemd/study-* /etc/systemd/system/ && sudo systemctl daemon-reload &&
   sudo systemctl enable --now study-backend study-frontend study-backup.timer`
6. nginx and TLS: see the header of `deploy/nginx/study-app.conf`.

## Switching to a faster, non-dev frontend later

In `study-frontend.service` replace `next dev` with `next start`, run `npm run build` in `frontend/`, then
`sudo systemctl daemon-reload && sudo systemctl restart study-frontend`. Frontend edits then need a rebuild +
restart to go live.
