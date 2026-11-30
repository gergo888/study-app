"""Global study schedule: every unlearned chapter (lesson) gets a one-hour slot in the study hours.

* Study hours are set per weekday (``study_hours.csv``); default: every day 17:00–20:00.
* One lesson = one ``LESSON_MINUTES`` slot; a 17:00–20:00 window gives slots at 17, 18 and 19.
* All materials share the slots. The sharing rule (``settings.csv`` ``schedule.sharing``) decides
  the order of the lessons; each material's chapters always keep their book order:
  ``alternate`` (round robin), ``sequential`` (one material after another), ``target`` (earliest
  exam/target date first, ``MaterialRow.plan_target``) or ``proportional`` (all finish together).
  The material order (``schedule.order``, else creation order) is the turn order / sequence.
* ``regenerate`` reschedules every unlearned chapter from now on. Learned chapters keep the slot
  they had if it is already in the past (history in the calendar). With ``keep_scheduled`` it only
  adds the lessons that have no slot yet and leaves the others where they are.
* Lessons can be placed by hand (``move``) or exchanged (``swap``); such lessons are ``pinned`` and
  Regenerate plans the others around them until their time has passed (or until a run with
  ``include_pinned`` plans them again too). A run can also be limited to some materials
  (``materials``); the others stay exactly as they are.
* ``preview`` runs the scheduler on unsaved settings (the Schedule dialog) without writing anything.
"""

from __future__ import annotations

import dataclasses
import re
from collections.abc import Iterator
from dataclasses import dataclass, field
from datetime import date, datetime, timedelta

from django.utils import timezone

from apps.core import tables
from apps.core.csvstore import data_lock
from apps.materials import services as material_services

LESSON_MINUTES = 60
DEFAULT_HOURS = ("17:00", "20:00")
MAX_DAYS = 5 * 365  # how far ahead the scheduler may go
DAY_NAMES = ("Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday")
TIME_RE = re.compile(r"^([01]\d|2[0-3]):[0-5]\d$")

SHARING = ("alternate", "sequential", "target", "proportional")
DEFAULT_SHARING = "alternate"
SHARING_KEY = "schedule.sharing"
ORDER_KEY = "schedule.order"


def now() -> datetime:
    return timezone.localtime()


def today() -> date:
    return timezone.localdate()


def to_minutes(hhmm: str) -> int:
    h, m = hhmm.split(":")
    return int(h) * 60 + int(m)


def to_hhmm(minutes: int) -> str:
    return f"{minutes // 60:02d}:{minutes % 60:02d}"


# ---------------------------------------------------------------- study hours


def get_hours() -> list[tables.StudyHoursRow]:
    """All seven weekdays (Mon..Sun); days never saved get the default hours."""
    saved = {r.weekday: r for r in tables.study_hours.all()}
    return [saved.get(d) or tables.StudyHoursRow(d, True, *DEFAULT_HOURS) for d in range(7)]


def check_hours(items: list[dict]) -> list[tables.StudyHoursRow]:
    """Validate study hours ``[{weekday, enabled, start, end}]`` (weekdays left out keep their value)."""
    if not isinstance(items, list):
        raise ValueError("hours must be a list")
    by_day = {r.weekday: r for r in get_hours()}
    for item in items:
        try:
            day = int(item["weekday"])
        except (KeyError, TypeError, ValueError):
            raise ValueError("Each study hours entry needs a weekday (0..6).") from None
        if not 0 <= day <= 6:
            raise ValueError(f"weekday must be 0..6, got {day}")
        start, end = str(item.get("start", "")), str(item.get("end", ""))
        if not (TIME_RE.match(start) and TIME_RE.match(end)):
            raise ValueError(f"{DAY_NAMES[day]}: times must be HH:MM")
        enabled = bool(item.get("enabled"))
        if enabled and to_minutes(end) - to_minutes(start) < LESSON_MINUTES:
            raise ValueError(f"{DAY_NAMES[day]}: the study time must be at least {LESSON_MINUTES} minutes long")
        by_day[day] = tables.StudyHoursRow(day, enabled, start, end)
    if not any(r.enabled for r in by_day.values()):
        raise ValueError("Enable at least one study day.")
    return [by_day[d] for d in range(7)]


def set_hours(items: list[dict]) -> list[tables.StudyHoursRow]:
    """Save study hours. ``items``: [{weekday, enabled, start, end}]; weekdays left out keep their value."""
    rows = check_hours(items)
    with data_lock():
        tables.study_hours.update(lambda _old: rows)
    return rows


def slot_starts(hours: tables.StudyHoursRow) -> list[int]:
    """Start times (minutes after midnight) of the lesson slots on a day with these hours."""
    if not hours.enabled:
        return []
    start, end = to_minutes(hours.start), to_minutes(hours.end)
    return list(range(start, end - LESSON_MINUTES + 1, LESSON_MINUTES))


def iter_slots(at: datetime, hours: list[tables.StudyHoursRow] | None = None) -> Iterator[tuple[date, int]]:
    """Free slots from ``at`` on; a slot that has started but not ended yet still counts.

    ``hours``: the seven weekdays' study hours (default: the saved ones).
    """
    hours = hours or get_hours()
    if not any(slot_starts(h) for h in hours):
        raise ValueError("No study hours are set.")
    first, cut = at.date(), at.hour * 60 + at.minute
    for i in range(MAX_DAYS):
        day = first + timedelta(days=i)
        for start in slot_starts(hours[day.weekday()]):
            if i == 0 and start + LESSON_MINUTES <= cut:
                continue
            yield day, start


# ---------------------------------------------------------------- sharing rule and material order


def _setting(key: str) -> str | None:
    row = tables.settings.first(key=key)
    return row.value if row else None


def _set_setting(key: str, value: str) -> None:
    """Caller holds ``data_lock``."""
    tables.settings.upsert(tables.SettingRow(key, value), key=("key",))


def get_sharing() -> str:
    value = _setting(SHARING_KEY)
    return value if value in SHARING else DEFAULT_SHARING


def material_order(order: list[str] | None = None) -> list[tables.MaterialRow]:
    """Materials in scheduling order: ``order`` (default: the saved one) first, the rest by creation time."""
    if order is None:
        order = [s for s in (_setting(ORDER_KEY) or "").split(",") if s]
    rank = {slug: i for i, slug in enumerate(order)}
    return sorted(tables.materials.all(), key=lambda m: (rank.get(m.slug, len(rank)), m.created_at))


def _colors() -> dict[str, int]:
    """Colour index per material: by creation time, so a material keeps its colour when reordered."""
    return {m.slug: i for i, m in enumerate(sorted(tables.materials.all(), key=lambda m: m.created_at))}


@dataclass
class Draft:
    """Everything the scheduler needs; the saved settings or the Schedule dialog's unsaved ones."""

    hours: list[tables.StudyHoursRow]
    sharing: str
    order: list[str]  # every material's slug, in scheduling order
    targets: dict[str, date | None] = field(default_factory=dict)
    keep_scheduled: bool = False
    # Per run (not saved): which materials to (re)schedule (None = all) and whether lessons placed
    # by hand are planned again too.
    materials: list[str] | None = None
    include_pinned: bool = False


def current_draft(keep_scheduled: bool = False) -> Draft:
    materials = material_order()
    return Draft(
        hours=get_hours(),
        sharing=get_sharing(),
        order=[m.slug for m in materials],
        targets={m.slug: m.plan_target for m in materials},
        keep_scheduled=keep_scheduled,
    )


def parse_draft(data) -> Draft:
    """The saved settings with the changes in ``data``.

    Keys: ``hours``, ``sharing``, ``order``, ``targets`` (saved by ``save_settings``) and, per run,
    ``keep_scheduled``, ``materials`` (slugs to reschedule) and ``include_pinned``.
    """
    if not isinstance(data, dict):
        raise ValueError("Expected a JSON object.")
    draft = current_draft()
    slugs = set(draft.order)
    if data.get("hours") is not None:
        draft.hours = check_hours(data["hours"])
    if data.get("sharing") is not None:
        if data["sharing"] not in SHARING:
            raise ValueError(f"Unknown sharing rule {data['sharing']!r}; use one of: {', '.join(SHARING)}.")
        draft.sharing = data["sharing"]
    if data.get("order") is not None:
        order = data["order"]
        if not isinstance(order, list) or not all(isinstance(s, str) for s in order):
            raise ValueError("order must be a list of material slugs.")
        unknown = [s for s in order if s not in slugs]
        if unknown:
            raise ValueError(f"Unknown study material: {unknown[0]}")
        if len(set(order)) != len(order):
            raise ValueError("A study material is listed twice in the order.")
        draft.order = order + [s for s in draft.order if s not in order]
    if data.get("targets") is not None:
        if not isinstance(data["targets"], dict):
            raise ValueError("targets must map material slugs to dates.")
        for slug, value in data["targets"].items():
            if slug not in slugs:
                raise ValueError(f"Unknown study material: {slug}")
            try:
                draft.targets[slug] = date.fromisoformat(str(value)) if value else None
            except ValueError:
                raise ValueError("Target dates must be YYYY-MM-DD.") from None
    if data.get("materials") is not None:
        chosen = data["materials"]
        if not isinstance(chosen, list) or not all(isinstance(s, str) for s in chosen):
            raise ValueError("materials must be a list of material slugs.")
        unknown = [s for s in chosen if s not in slugs]
        if unknown:
            raise ValueError(f"Unknown study material: {unknown[0]}")
        draft.materials = chosen
    draft.keep_scheduled = bool(data.get("keep_scheduled", False))
    draft.include_pinned = bool(data.get("include_pinned", False))
    return draft


def _round_robin(queues: list[tuple[str, list]]) -> list:
    out = []
    for i in range(max((len(q) for _, q in queues), default=0)):
        out.extend(q[i] for _, q in queues if i < len(q))
    return out


def lesson_order(queues: list[tuple[str, list]], sharing: str, targets: dict[str, date | None]) -> list:
    """Merge the materials' lesson queues into one sequence according to the sharing rule.

    ``queues``: ``(slug, lessons in book order)`` in material order; book order is always kept.
    """
    if sharing == "sequential":
        return [x for _, q in queues for x in q]
    if sharing == "proportional":
        # Lesson j of a material with n lessons is due when (j + 1) / n of the whole plan is done:
        # every material gets slots in proportion to its size and all of them end in the last
        # slots (a small material starts later instead of finishing early).
        keyed = [((j + 1) / len(q), rank, j, x) for rank, (_, q) in enumerate(queues) for j, x in enumerate(q)]
        return [k[3] for k in sorted(keyed, key=lambda k: k[:3])]
    if sharing == "target":
        dated = sorted(
            (i for i, (slug, _) in enumerate(queues) if targets.get(slug)), key=lambda i: (targets[queues[i][0]], i)
        )
        undated = [qu for qu in queues if not targets.get(qu[0])]
        return [x for i in dated for x in queues[i][1]] + _round_robin(undated)
    return _round_robin(queues)


# ---------------------------------------------------------------- scheduling


def _at(day: date, minutes: int) -> datetime:
    return timezone.make_aware(datetime.combine(day, datetime.min.time()) + timedelta(minutes=minutes))


def _session_start(row: tables.PlanRow) -> datetime:
    return _at(row.scheduled_date, to_minutes(row.start_time))


def _session_end(row: tables.PlanRow) -> datetime:
    return _at(row.scheduled_date, to_minutes(row.start_time) + row.minutes)


def _write(rows: list[tables.PlanRow]) -> None:
    """Store sessions in time order, renumbering ``order``."""
    rows = sorted(rows, key=lambda r: (r.scheduled_date, r.start_time, r.material))
    rows = [dataclasses.replace(r, order=i) for i, r in enumerate(rows, 1)]
    tables.plan.update(lambda _old: rows)


def _plan(at: datetime, draft: Draft) -> tuple[list[tables.PlanRow], list[tables.PlanRow]]:
    """Work out the schedule for ``draft`` without writing it: ``(kept rows, new rows)``.

    Kept as they are: learned chapters' past sessions (history); every session of a material that
    is not in ``draft.materials``; sessions placed by hand (``pinned``) that have not ended yet,
    unless ``include_pinned``; and, with ``keep_scheduled``, every session of an unlearned chapter.
    New sessions are planned around the kept ones.
    """
    existing = {(r.material, r.chapter): r for r in tables.plan.all()}
    chosen = None if draft.materials is None else set(draft.materials)
    kept: list[tables.PlanRow] = []
    queues: list[tuple[str, list[tuple[str, tables.ChapterRow]]]] = []
    for m in material_order(draft.order):
        todo = []
        for c in material_services.material_chapters(m.slug):
            row = existing.get((m.slug, c.key))
            if c.status == "learned":
                if row and _session_start(row) < at:
                    kept.append(row)  # history: a learned chapter keeps its past slot
            elif chosen is not None and m.slug not in chosen:
                if row:
                    kept.append(row)  # material left out of this run: stays exactly as it is
            elif row and (
                draft.keep_scheduled or (row.pinned and not draft.include_pinned and _session_end(row) > at)
            ):
                kept.append(row)  # already scheduled and asked to keep it, or placed by hand and still ahead
            else:
                todo.append((m.slug, c))
        if todo:
            queues.append((m.slug, todo))

    turns = lesson_order(queues, draft.sharing, draft.targets)

    busy: dict[date, list[tuple[int, int]]] = {}
    for r in kept:
        start = to_minutes(r.start_time)
        busy.setdefault(r.scheduled_date, []).append((start, start + r.minutes))
    free = (
        (day, start)
        for day, start in iter_slots(at, draft.hours)
        if not any(start < e and s < start + LESSON_MINUTES for s, e in busy.get(day, ()))
    )

    new_rows = []
    for slug, chapter in turns:
        try:
            day, start = next(free)
        except StopIteration:
            raise ValueError("The schedule would run more than 5 years ahead; add more study hours.") from None
        new_rows.append(tables.PlanRow(slug, chapter.key, 0, day, to_hhmm(start), LESSON_MINUTES, False))
    return kept, new_rows


def regenerate(
    at: datetime | None = None,
    keep_scheduled: bool = False,
    materials: list[str] | None = None,
    include_pinned: bool = False,
) -> dict:
    """Schedule the unlearned chapters from ``at`` (default: now) with the saved settings.

    ``keep_scheduled``: leave lessons that already have a slot where they are; only schedule the rest.
    ``materials``: only (re)schedule these materials (default: all); the others stay as they are.
    ``include_pinned``: plan lessons placed by hand again too (they lose their pin).
    """
    at = timezone.localtime(at) if at else now()
    with data_lock():
        draft = current_draft(keep_scheduled=keep_scheduled)
        draft.materials, draft.include_pinned = materials, include_pinned
        kept, new_rows = _plan(at, draft)
        _write(kept + new_rows)
    return {
        "scheduled": len(new_rows),
        "first": new_rows[0].scheduled_date.isoformat() if new_rows else None,
        "last": new_rows[-1].scheduled_date.isoformat() if new_rows else None,
    }


def preview(data=None, at: datetime | None = None) -> dict:
    """What the schedule would look like with the (unsaved) settings in ``data``; writes nothing.

    Per material, in the draft's order: its unlearned lessons, how many get a new slot, the first
    and last date of its unlearned lessons, and whether the last one misses its target date.
    """
    at = timezone.localtime(at) if at else now()
    draft = parse_draft(data or {})
    kept, new_rows = _plan(at, draft)
    unlearned = {(c.material, c.key) for c in tables.chapters.all() if c.status != "learned"}
    colors = _colors()
    materials = []
    for m in material_order(draft.order):
        dates = sorted(r.scheduled_date for r in kept + new_rows if r.material == m.slug and (r.material, r.chapter) in unlearned)
        target = draft.targets.get(m.slug)
        materials.append(
            {
                "slug": m.slug,
                "title": m.title,
                "color": colors[m.slug],
                "todo": sum(1 for s, _ in unlearned if s == m.slug),
                "new": sum(1 for r in new_rows if r.material == m.slug),
                "first": dates[0].isoformat() if dates else None,
                "last": dates[-1].isoformat() if dates else None,
                "target": target.isoformat() if target else None,
                "misses_target": bool(target and dates and dates[-1] > target),
            }
        )
    lasts = [m["last"] for m in materials if m["last"]]
    return {"sharing": draft.sharing, "scheduled": len(new_rows), "last": max(lasts) if lasts else None, "materials": materials}


def save_settings(data, at: datetime | None = None) -> dict:
    """Save study hours, sharing rule, material order and target dates, then regenerate the schedule."""
    draft = parse_draft(data)
    with data_lock():
        tables.study_hours.update(lambda _old: draft.hours)
        _set_setting(SHARING_KEY, draft.sharing)
        _set_setting(ORDER_KEY, ",".join(draft.order))
        tables.materials.update(
            lambda rows: [
                dataclasses.replace(m, plan_target=draft.targets[m.slug]) if m.slug in draft.targets else m for m in rows
            ]
        )
        return regenerate(
            at=at, keep_scheduled=draft.keep_scheduled, materials=draft.materials, include_pinned=draft.include_pinned
        )


def settings_summary() -> dict:
    """The saved sharing rule and the materials in scheduling order, for the Schedule dialog."""
    rows = {(r.material, r.chapter): r for r in tables.plan.all()}
    t = now()
    colors = _colors()
    materials = []
    for m in material_order():
        unlearned = [c for c in material_services.material_chapters(m.slug) if c.status != "learned"]
        mine = [rows[(m.slug, c.key)] for c in unlearned if (m.slug, c.key) in rows]
        materials.append(
            {
                "slug": m.slug,
                "title": m.title,
                "color": colors[m.slug],
                "target": m.plan_target.isoformat() if m.plan_target else None,
                "unlearned": len(unlearned),
                "scheduled": len(mine),
                "unscheduled": len(unlearned) - len(mine),
                "pinned": sum(1 for r in mine if r.pinned and _session_end(r) > t),  # placed by hand, still ahead
            }
        )
    return {"sharing": get_sharing(), "materials": materials}


# ---------------------------------------------------------------- manual changes


def _describe(row: tables.PlanRow) -> str:
    c = tables.chapters.first(material=row.material, key=row.chapter)
    end = to_hhmm(to_minutes(row.start_time) + row.minutes)
    return f"“{c.title if c else row.chapter}” ({row.scheduled_date.isoformat()} {row.start_time}–{end})"


def _unlearned(slug: str, key: str) -> tables.ChapterRow:
    chapter = material_services.get_chapter(slug, key)  # 404 if missing
    if chapter.status == "learned":
        raise ValueError("This lesson is already learned.")
    return chapter


def move(slug: str, key: str, day: date, start: str, at: datetime | None = None) -> tables.PlanRow:
    """Put a lesson at ``day`` ``start`` by hand (also schedules a lesson that has no slot yet).

    Dropping it exactly on another lesson's start swaps the two; a partial overlap is an error.
    The lesson is pinned: Regenerate leaves it there.
    """
    at = timezone.localtime(at) if at else now()
    _unlearned(slug, key)
    if not TIME_RE.match(start):
        raise ValueError("The time must be HH:MM.")
    begin = to_minutes(start)
    if begin + LESSON_MINUTES > 24 * 60:
        raise ValueError("The lesson must end by midnight.")
    if _at(day, begin + LESSON_MINUTES) <= at:
        raise ValueError("Pick a time that is not over yet.")
    with data_lock():
        rows = tables.plan.all()
        mine = next((r for r in rows if (r.material, r.chapter) == (slug, key)), None)
        others = [r for r in rows if r is not mine]
        same_start = next((r for r in others if r.scheduled_date == day and r.start_time == start), None)
        if same_start is not None:
            if mine is None:
                raise ValueError(f"That time is taken by {_describe(same_start)}.")
            swap((slug, key), (same_start.material, same_start.chapter), at=at)
            return tables.plan.first(material=slug, chapter=key)
        for r in others:
            s = to_minutes(r.start_time)
            if r.scheduled_date == day and begin < s + r.minutes and s < begin + LESSON_MINUTES:
                raise ValueError(f"It would overlap {_describe(r)}.")
        row = tables.PlanRow(slug, key, 0, day, start, LESSON_MINUTES, True)
        _write(others + [row])
    return row


def swap(a: tuple[str, str], b: tuple[str, str], at: datetime | None = None) -> None:
    """Exchange the time slots of two scheduled, unlearned, not yet finished lessons (both get pinned)."""
    at = timezone.localtime(at) if at else now()
    if a == b:
        raise ValueError("Pick two different lessons.")
    with data_lock():
        rows = tables.plan.all()
        found = {(r.material, r.chapter): r for r in rows}
        pair = []
        for slug, key in (a, b):
            _unlearned(slug, key)
            row = found.get((slug, key))
            if row is None:
                raise ValueError("Only scheduled lessons can be swapped.")
            if _session_end(row) <= at:
                raise ValueError(f"{_describe(row)} is already over; regenerate the schedule instead.")
            pair.append(row)
        ra, rb = pair
        new_a = dataclasses.replace(ra, scheduled_date=rb.scheduled_date, start_time=rb.start_time, minutes=rb.minutes, pinned=True)
        new_b = dataclasses.replace(rb, scheduled_date=ra.scheduled_date, start_time=ra.start_time, minutes=ra.minutes, pinned=True)
        _write([r for r in rows if r is not ra and r is not rb] + [new_a, new_b])


def unpin(slug: str, key: str) -> None:
    """Let the scheduler place this lesson again at the next Regenerate (it stays where it is until then)."""
    with data_lock():
        rows = tables.plan.all()
        if not any((r.material, r.chapter) == (slug, key) for r in rows):
            raise ValueError("This lesson is not scheduled.")
        _write([dataclasses.replace(r, pinned=False) if (r.material, r.chapter) == (slug, key) else r for r in rows])


def unscheduled_count() -> int:
    """Unlearned chapters without a session (e.g. a material imported after the last regenerate)."""
    planned = {(r.material, r.chapter) for r in tables.plan.all()}
    return sum(1 for c in tables.chapters.all() if c.status != "learned" and (c.material, c.key) not in planned)


def sessions(start: date, end: date) -> list[dict]:
    """Sessions between two local dates (inclusive), with chapter and material details."""
    color = _colors()
    titles = {m.slug: m.title for m in tables.materials.all()}
    chapters = {(c.material, c.key): c for c in tables.chapters.all()}
    out = []
    for r in sorted(tables.plan.all(), key=lambda r: (r.scheduled_date, r.start_time)):
        c = chapters.get((r.material, r.chapter))
        if c is None or not start <= r.scheduled_date <= end:
            continue
        out.append(
            {
                "material": r.material,
                "material_title": titles.get(r.material, r.material),
                "color": color.get(r.material, 0),
                "chapter": r.chapter,
                "code": c.code,
                "title": c.title,
                "status": c.status,
                "date": r.scheduled_date.isoformat(),
                "start": r.start_time,
                "end": to_hhmm(to_minutes(r.start_time) + r.minutes),
                "pinned": r.pinned,
            }
        )
    return out


def plan_status(slug: str) -> dict:
    chapters = {c.key: c for c in material_services.material_chapters(slug)}
    rows = sorted(tables.plan.filter(material=slug), key=lambda r: (r.scheduled_date, r.start_time))
    t = today()
    # Only chapters planned for *earlier* days count as behind; today's chapter is still on time.
    behind = sum(
        1 for r in rows if r.scheduled_date < t and chapters.get(r.chapter) and chapters[r.chapter].status != "learned"
    )
    planned = {r.chapter for r in rows}
    next_up = next((c for c in sorted(chapters.values(), key=lambda c: c.order) if c.status != "learned"), None)
    return {
        "has_plan": bool(rows),
        "total": len(chapters),
        "learned": sum(1 for c in chapters.values() if c.status == "learned"),
        "scheduled_by_today": sum(1 for r in rows if r.scheduled_date <= t),
        "behind": behind,
        "on_track": behind == 0,
        "unscheduled": sum(1 for c in chapters.values() if c.status != "learned" and c.key not in planned),
        "next_chapter": next_up.key if next_up else None,
        "items": {r.chapter: r.scheduled_date.isoformat() for r in rows},
        "times": {r.chapter: r.start_time for r in rows},
        "pinned": {r.chapter: r.pinned for r in rows},
    }
