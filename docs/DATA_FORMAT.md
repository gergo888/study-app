# State format (CSV)

All state that is not learning content lives in `data/*.csv` (path: `DATA_ROOT`). The tables are
defined in `backend/apps/core/tables.py`; the CSV header must match the dataclass, otherwise the app
refuses to read the file. The one exception: columns added at the *end* of a dataclass read as empty
(their default) from older files, and the next write stores the new header.

Conventions: UTF-8, comma separated, header row; booleans `1`/`0`; timestamps ISO-8601 in UTC;
dates `YYYY-MM-DD`; empty cell = no value. Mutable tables are rewritten atomically; logs are
append-only. Do not edit these files while the app is running.

| File | Kind | Written by |
|---|---|---|
| `materials.csv` | mutable | material create/update, PDF upload, target dates in the Schedule dialog |
| `chapters.csv` | mutable | PDF import / chapter rebuild, status changes, learned check |
| `schedule.csv` | mutable | the Schedule dialog (Schedule / Reschedule), moving/swapping lessons; chapter delete/rebuild |
| `study_hours.csv` | mutable | study hours in the Schedule dialog |
| `settings.csv` | mutable | the Schedule dialog (sharing rule, material order) |
| `doc_index.csv` | mutable | content sync (which Markdown version was indexed) |
| `points.csv` | mutable | content sync |
| `cards.csv` | mutable | content sync, answers (FSRS), "Still valid" |
| `review_log.csv` | append-only | every flashcard / quiz answer |
| `activity.csv` | append-only | every answer and every memorize reveal / write-out |
| `xp.csv` | append-only | every correct flashcard / quiz answer |

## materials.csv

| Column | Meaning |
|---|---|
| `slug` | Id used in URLs and folder names (`comptia-a-plus`). |
| `title`, `description` | Display texts. |
| `pdf_path`, `pdf_name` | Stored PDF (relative to `MEDIA_ROOT`) and its original file name. |
| `page_count` | Pages of the PDF. |
| `chapter_level` | Outline level used to build chapters (0 = none yet). |
| `plan_target` | Optional exam/target date (`YYYY-MM-DD`) used by the *Earliest target first* sharing rule. |
| `plan_start`, `study_weekdays` | **Unused** since the global schedule replaced per-material plans; kept so existing files still match the header. |
| `created_at` | Creation time. |

## chapters.csv

| Column | Meaning |
|---|---|
| `material`, `key` | Material slug and chapter key (`1A`); together they identify a chapter. |
| `order` | Position in the book. |
| `code`, `title` | `Topic 1A`, `Explain Cable Types and Connectors`. |
| `group_title`, `group_subtitle` | Parent outline entry (`Lesson 1`) and its title. |
| `start_page`, `end_page` | 1-based, inclusive page range in the PDF. |
| `status` | `not_started`, `reading`, `read`, `learned`. |
| `read_at`, `learned_at` | When it was marked read / learned. |
| `learned_via` | `quiz`, `flashcards`, `reveal` (memorize mode) or `manual`. |

## schedule.csv

One row per scheduled lesson (study session) of the global schedule — one chapter in one time slot.
Replaces the old `plan.csv`, which is no longer read.

| Column | Meaning |
|---|---|
| `material`, `chapter` | The chapter (lesson). |
| `order` | Position in the whole schedule (all materials). |
| `scheduled_date` | Local date of the session. |
| `start_time` | Local start time, `HH:MM`. |
| `minutes` | Length (60: one lesson = one hour). |
| `pinned` | `1` if the lesson was moved or swapped by hand: rescheduling keeps it there until its time has passed, unless "Lessons placed by hand" is ticked in the Schedule dialog (then it is planned again and the flag is cleared). |

## study_hours.csv

`weekday` (`0`=Monday … `6`=Sunday), `enabled`, `start`, `end` (`HH:MM`). When the file is empty,
every day defaults to 17:00–20:00.

## settings.csv

App-wide settings, one `key`,`value` pair per row. A missing file or key means the default.

| Key | Value |
|---|---|
| `schedule.sharing` | How the materials share the study hours: `alternate` (default, take turns), `sequential` (one after another), `target` (earliest target date first, then the others take turns) or `proportional` (finish together). |
| `schedule.order` | Material slugs separated by commas: the turn order / sequence. Materials not listed follow by creation time; unknown slugs are ignored. |

## doc_index.csv

`material`, `chapter`, `kind` (`summary`/`flashcards`/`quiz`), `sha256` of the indexed file,
`parsed_ok`, `indexed_at`. When a file's sha differs, the chapter is reindexed.

## points.csv

| Column | Meaning |
|---|---|
| `material`, `chapter`, `point_key` | The bullet point (`{#usb-2}`). |
| `section_key`, `order` | Where it is in the summary. |
| `content_hash` | Hash of its titles and texts (EN + HU). |
| `archived` | `1` when the point no longer exists in the Markdown (history is kept). |

## cards.csv

| Column | Meaning |
|---|---|
| `material`, `chapter`, `kind`, `card_key` | The card: `kind` is `flashcard` or `quiz`; `card_key` is `usb-2` or `usb-2.2` for an extra card. |
| `point_key` | The bullet point it belongs to. |
| `text_hash` | Hash of the card's own text. |
| `basis_hash` | `content_hash` of the point when the card was last written or confirmed. Differs from the point's current hash → card is **outdated**. |
| `archived` | `1` when the card no longer exists in the Markdown. |
| `fsrs_card_id`, `fsrs_state`, `step`, `stability`, `difficulty`, `due`, `last_review` | FSRS scheduling state (empty until the first answer). `fsrs_state`: 1 learning, 2 review, 3 relearning. |
| `reps`, `lapses` | Number of answers, number of times forgotten after being learned. |

## review_log.csv

`ts`, `material`, `chapter`, `kind`, `card_key`, `rating` (FSRS 1 Again · 2 Hard · 3 Good · 4 Easy;
quiz: correct = 3, wrong = 1), `selected_index` (quiz only), `correct`, `context` (`learn` or
`review`).

## activity.csv

`ts`, `material`, `chapter`, `point_key`, `kind` (`flashcard`, `quiz`, `reveal`, `write`), `result`
(`correct`, `partial`, `wrong`, `seen`), `context`. Drives the progress chips next to each bullet point
and the "chapter learned" rules.

## xp.csv

`ts`, `amount`, `reason` (`flashcard_correct`, `quiz_correct`), `material`, `chapter`, `ref` (card
key). Total XP is the sum of `amount`; level *n* starts at 50 × (n − 1)² XP.
