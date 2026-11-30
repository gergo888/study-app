"""Global schedule: one lesson per one-hour slot in the study hours, materials take turns."""

from datetime import date, datetime, timedelta

import pytest
from django.utils import timezone

from apps.core import tables
from apps.materials import services
from apps.study import plan

from .conftest import post

MONDAY = date(2030, 1, 7)


def at(day: date, hhmm: str) -> datetime:
    h, m = map(int, hhmm.split(":"))
    return timezone.make_aware(datetime(day.year, day.month, day.day, h, m))


def add_material(slug: str, lessons: int, created: datetime) -> None:
    tables.materials.update(
        lambda rows: rows + [tables.MaterialRow(slug, slug.upper(), "", "", "", 0, 1, None, None, "", created)]
    )
    tables.chapters.update(
        lambda rows: rows
        + [
            tables.ChapterRow(slug, f"c{i}", i, "", f"{slug} {i}", "", "", i, i, "not_started", None, None, "")
            for i in range(1, lessons + 1)
        ]
    )


def schedule() -> list[tuple[str, str, str]]:
    """[(weekday+time, material, chapter)] in schedule order, e.g. ("Mon 17:00", "a", "c1")."""
    days = ("Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun")
    rows = sorted(tables.plan.all(), key=lambda r: r.order)
    return [(f"{days[r.scheduled_date.weekday()]} {r.start_time}", r.material, r.chapter) for r in rows]


@pytest.fixture
def two_materials():
    add_material("a", 3, at(MONDAY, "00:00") - timedelta(days=10))
    add_material("b", 2, at(MONDAY, "00:00") - timedelta(days=5))


def test_default_hours_are_17_to_20_every_day():
    hours = plan.get_hours()
    assert [(h.weekday, h.enabled, h.start, h.end) for h in hours] == [(d, True, "17:00", "20:00") for d in range(7)]


def test_materials_take_turns_in_one_hour_slots(two_materials):
    result = plan.regenerate(at=at(MONDAY, "08:00"))
    assert result["scheduled"] == 5
    assert schedule() == [
        ("Mon 17:00", "a", "c1"),
        ("Mon 18:00", "b", "c1"),
        ("Mon 19:00", "a", "c2"),
        ("Tue 17:00", "b", "c2"),
        ("Tue 18:00", "a", "c3"),
    ]
    assert all(r.minutes == 60 for r in tables.plan.all())


def test_starts_now_and_keeps_the_running_slot(two_materials):
    plan.regenerate(at=at(MONDAY, "18:30"))  # the 18:00 slot is still running
    assert schedule()[:2] == [("Mon 18:00", "a", "c1"), ("Mon 19:00", "b", "c1")]
    plan.regenerate(at=at(MONDAY, "19:00"))  # 18:00–19:00 is over
    assert schedule()[:2] == [("Mon 19:00", "a", "c1"), ("Tue 17:00", "b", "c1")]


def test_per_weekday_hours(two_materials):
    hours = [{"weekday": d, "enabled": False, "start": "17:00", "end": "20:00"} for d in range(7)]
    hours[5] = {"weekday": 5, "enabled": True, "start": "09:00", "end": "11:30"}  # Sat: 2 full hours
    plan.set_hours(hours)
    plan.regenerate(at=at(MONDAY, "08:00"))
    assert [s for s, _, _ in schedule()] == ["Sat 09:00", "Sat 10:00", "Sat 09:00", "Sat 10:00", "Sat 09:00"]
    dates = sorted({r.scheduled_date for r in tables.plan.all()})
    assert [d - MONDAY for d in dates] == [timedelta(days=5), timedelta(days=12), timedelta(days=19)]


def test_learned_lessons_keep_past_slots_and_free_future_ones(two_materials):
    plan.regenerate(at=at(MONDAY, "08:00"))
    services.set_chapter_status("a", "c1", "learned")  # its slot, Mon 17:00, is in the past on Tuesday
    services.set_chapter_status("b", "c2", "learned")  # learned before its Tue 17:00 slot
    plan.regenerate(at=at(MONDAY + timedelta(days=1), "08:00"))
    assert schedule() == [
        ("Mon 17:00", "a", "c1"),  # history
        ("Tue 17:00", "a", "c2"),
        ("Tue 18:00", "b", "c1"),
        ("Tue 19:00", "a", "c3"),
    ]


def test_hours_validation():
    with pytest.raises(ValueError, match="at least 60 minutes"):
        plan.set_hours([{"weekday": 0, "enabled": True, "start": "17:00", "end": "17:45"}])
    with pytest.raises(ValueError, match="at least one study day"):
        plan.set_hours([{"weekday": d, "enabled": False, "start": "17:00", "end": "20:00"} for d in range(7)])
    with pytest.raises(ValueError, match="HH:MM"):
        plan.set_hours([{"weekday": 0, "enabled": True, "start": "5pm", "end": "20:00"}])


def test_schedule_api(client_logged_in, two_materials):
    c = client_logged_in
    hours = [{"weekday": d, "enabled": True, "start": "18:00", "end": "20:00"} for d in range(7)]
    r = post(c, "/api/schedule/hours/", {"hours": hours}, method="put")
    assert r.status_code == 200, r.content
    body = r.json()
    assert body["scheduled"] == 5 and body["unscheduled"] == 0 and body["hours"][0]["start"] == "18:00"

    first = date.fromisoformat(body["first"])
    r = c.get(f"/api/schedule/?start={first}&end={first + timedelta(days=6)}")
    sessions = r.json()["sessions"]
    assert len(sessions) == 5
    s = sessions[0]
    assert s["material"] == "a" and s["material_title"] == "A" and s["color"] == 0
    assert s["chapter"] == "c1" and s["title"] == "a 1" and s["status"] == "not_started"
    assert (int(s["end"][:2]) - int(s["start"][:2])) == 1

    add_material("c", 1, timezone.now())
    assert c.get(f"/api/schedule/?start={first}&end={first}").json()["unscheduled"] == 1
    assert c.get("/api/materials/c/plan/").json()["unscheduled"] == 1
    assert c.get("/api/schedule/?start=2030-01-10&end=2030-01-01").status_code == 400
    bad = [{"weekday": 0, "enabled": True, "start": "20:00", "end": "17:00"}]
    assert post(c, "/api/schedule/hours/", {"hours": bad}, method="put").status_code == 400


# ---------------------------------------------------------------- manual changes


def placed() -> dict[tuple[str, str], tuple[str, bool]]:
    days = ("Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun")
    return {
        (r.material, r.chapter): (f"{days[r.scheduled_date.weekday()]} {r.start_time}", r.pinned) for r in tables.plan.all()
    }


@pytest.fixture
def scheduled(two_materials):
    plan.regenerate(at=at(MONDAY, "08:00"))
    # Mon 17 a1, Mon 18 b1, Mon 19 a2, Tue 17 b2, Tue 18 a3


def test_move_to_a_free_time_pins_it_and_regenerate_plans_around_it(scheduled):
    now = at(MONDAY, "08:00")
    plan.move("a", "c3", MONDAY, "14:30", at=now)  # outside the study hours is allowed
    assert placed()[("a", "c3")] == ("Mon 14:30", True)
    plan.move("b", "c2", MONDAY + timedelta(days=1), "18:00", at=now)  # Tue 18:00 is now free
    plan.regenerate(at=now)
    assert schedule() == [
        ("Mon 14:30", "a", "c3"),
        ("Mon 17:00", "a", "c1"),
        ("Mon 18:00", "b", "c1"),
        ("Mon 19:00", "a", "c2"),
        ("Tue 18:00", "b", "c2"),  # kept; the scheduler had nothing left to put around it
    ]


def test_regenerate_skips_slots_taken_by_pinned_lessons(scheduled):
    now = at(MONDAY, "08:00")
    plan.move("b", "c2", MONDAY, "17:00", at=now)  # lands exactly on a1 → swap
    assert placed()[("b", "c2")] == ("Mon 17:00", True) and placed()[("a", "c1")] == ("Tue 17:00", True)
    plan.unpin("a", "c1")
    plan.regenerate(at=now)
    assert schedule() == [
        ("Mon 17:00", "b", "c2"),  # pinned: the round robin goes around it
        ("Mon 18:00", "a", "c1"),
        ("Mon 19:00", "b", "c1"),
        ("Tue 17:00", "a", "c2"),
        ("Tue 18:00", "a", "c3"),
    ]


def test_swap(scheduled):
    plan.swap(("a", "c1"), ("b", "c2"), at=at(MONDAY, "08:00"))
    assert placed()[("a", "c1")] == ("Tue 17:00", True)
    assert placed()[("b", "c2")] == ("Mon 17:00", True)
    with pytest.raises(ValueError, match="different"):
        plan.swap(("a", "c1"), ("a", "c1"))
    with pytest.raises(ValueError, match="already over"):
        plan.swap(("b", "c2"), ("a", "c2"), at=at(MONDAY, "18:30"))  # b2 is now Mon 17:00–18:00


def test_move_errors(scheduled):
    now = at(MONDAY, "08:00")
    with pytest.raises(ValueError, match="overlap"):
        plan.move("a", "c3", MONDAY, "17:30", at=now)
    with pytest.raises(ValueError, match="not over"):
        plan.move("a", "c3", MONDAY, "06:00", at=now)
    with pytest.raises(ValueError, match="midnight"):
        plan.move("a", "c3", MONDAY, "23:30", at=now)
    services.set_chapter_status("a", "c3", "learned")
    with pytest.raises(ValueError, match="already learned"):
        plan.move("a", "c3", MONDAY, "21:00", at=now)


def test_place_an_unscheduled_lesson_by_hand(scheduled):
    add_material("c", 1, timezone.now())
    now = at(MONDAY, "08:00")
    with pytest.raises(ValueError, match="taken by"):
        plan.move("c", "c1", MONDAY, "17:00", at=now)  # nothing to swap with
    plan.move("c", "c1", MONDAY, "20:00", at=now)
    assert placed()[("c", "c1")] == ("Mon 20:00", True)
    assert plan.unscheduled_count() == 0


def test_manual_scheduling_api(client_logged_in, scheduled, monkeypatch):
    monkeypatch.setattr(plan, "now", lambda: at(MONDAY, "08:00"))
    c = client_logged_in
    r = post(c, "/api/schedule/sessions/a/c3/", {"date": str(MONDAY), "start": "21:00"}, method="put")
    assert r.status_code == 200, r.content
    assert placed()[("a", "c3")] == ("Mon 21:00", True)
    s = c.get(f"/api/schedule/?start={MONDAY}&end={MONDAY}").json()["sessions"]
    assert [(x["start"], x["pinned"]) for x in s][-1] == ("21:00", True)
    assert c.get("/api/chapters/a/c3/").json()["scheduled_pinned"] is True

    r = post(c, "/api/schedule/swap/", {"a": {"material": "a", "chapter": "c1"}, "b": {"material": "b", "chapter": "c1"}})
    assert r.status_code == 200 and placed()[("a", "c1")] == ("Mon 18:00", True)

    r = post(c, "/api/schedule/sessions/a/c1/", {"pinned": False}, method="patch")
    assert r.status_code == 200 and placed()[("a", "c1")] == ("Mon 18:00", False)

    bad = post(c, "/api/schedule/sessions/a/c2/", {"date": str(MONDAY), "start": "17:30"}, method="put")
    assert bad.status_code == 400 and "overlap" in bad.json()["detail"]
    assert post(c, "/api/schedule/sessions/a/nope/", {"date": str(MONDAY), "start": "21:00"}, method="put").status_code == 404


# ---------------------------------------------------------------- sharing rules and the Schedule dialog


def test_one_after_another_in_the_chosen_order(two_materials):
    plan.save_settings({"sharing": "sequential", "order": ["b"]}, at=at(MONDAY, "08:00"))
    assert schedule() == [
        ("Mon 17:00", "b", "c1"),
        ("Mon 18:00", "b", "c2"),
        ("Mon 19:00", "a", "c1"),
        ("Tue 17:00", "a", "c2"),
        ("Tue 18:00", "a", "c3"),
    ]
    assert [m.slug for m in plan.material_order()] == ["b", "a"]  # materials left out follow by creation time
    assert plan.get_sharing() == "sequential"


def test_earliest_target_first_then_the_others_alternate(two_materials):
    add_material("c", 2, at(MONDAY, "00:00") - timedelta(days=1))
    plan.save_settings({"sharing": "target", "targets": {"c": "2030-02-01"}}, at=at(MONDAY, "08:00"))
    assert [(t, m) for t, m, _ in schedule()] == [
        ("Mon 17:00", "c"),
        ("Mon 18:00", "c"),
        ("Mon 19:00", "a"),
        ("Tue 17:00", "b"),
        ("Tue 18:00", "a"),
        ("Tue 19:00", "b"),
        ("Wed 17:00", "a"),
    ]
    plan.save_settings({"targets": {"b": "2030-01-20"}}, at=at(MONDAY, "08:00"))  # b's target is earlier than c's
    assert [m for _, m, _ in schedule()] == ["b", "b", "c", "c", "a", "a", "a"]


def test_finish_together_spreads_the_smaller_material():
    add_material("a", 6, at(MONDAY, "00:00") - timedelta(days=10))
    add_material("b", 2, at(MONDAY, "00:00") - timedelta(days=5))
    plan.save_settings({"sharing": "proportional"}, at=at(MONDAY, "08:00"))
    assert [m for _, m, _ in schedule()] == ["a", "a", "a", "b", "a", "a", "a", "b"]
    last = {m: t for t, m, _ in schedule()}
    assert last == {"a": "Wed 17:00", "b": "Wed 18:00"}  # both end in the last two slots


def test_keep_scheduled_only_adds_the_new_lessons(scheduled):
    add_material("c", 2, at(MONDAY, "00:00") - timedelta(days=1))
    before = placed()
    result = plan.regenerate(at=at(MONDAY, "08:00"), keep_scheduled=True)
    assert result["scheduled"] == 2
    after = placed()
    assert {k: v for k, v in after.items() if k[0] != "c"} == before
    assert after[("c", "c1")] == ("Tue 19:00", False) and after[("c", "c2")] == ("Wed 17:00", False)

    plan.regenerate(at=at(MONDAY, "08:00"))  # without keeping: c takes its turns among the others
    assert [m for _, m, _ in schedule()] == ["a", "b", "c", "a", "b", "c", "a"]


def test_preview_writes_nothing(scheduled):
    before = tables.plan.all()
    p = plan.preview({"sharing": "sequential", "order": ["b"]}, at=at(MONDAY, "08:00"))
    assert tables.plan.all() == before and tables.settings.all() == []
    assert p["scheduled"] == 5 and p["last"] == "2030-01-08"
    b, a = p["materials"]
    assert (b["slug"], b["todo"], b["new"], b["first"], b["last"]) == ("b", 2, 2, "2030-01-07", "2030-01-07")
    assert (a["slug"], a["first"], a["last"], a["misses_target"]) == ("a", "2030-01-07", "2030-01-08", False)

    p = plan.preview({"sharing": "target", "targets": {"b": "2030-01-06"}}, at=at(MONDAY, "08:00"))
    b = next(m for m in p["materials"] if m["slug"] == "b")
    assert b["target"] == "2030-01-06" and b["misses_target"] is True
    p = plan.preview({"keep_scheduled": True}, at=at(MONDAY, "08:00"))
    assert p["scheduled"] == 0 and p["last"] == "2030-01-08"


def test_schedule_settings_api(client_logged_in, two_materials, monkeypatch):
    monkeypatch.setattr(plan, "now", lambda: at(MONDAY, "08:00"))
    c = client_logged_in
    body = c.get("/api/schedule/settings/").json()
    assert body["sharing"] == "alternate" and body["unscheduled"] == 5 and len(body["hours"]) == 7
    assert body["materials"][0] == {
        "slug": "a", "title": "A", "color": 0, "target": None, "unlearned": 3, "scheduled": 0, "unscheduled": 3, "pinned": 0,
    }

    r = post(c, "/api/schedule/preview/", {"sharing": "proportional"})
    assert r.status_code == 200 and r.json()["scheduled"] == 5 and tables.plan.all() == []

    r = post(c, "/api/schedule/settings/", {"sharing": "target", "order": ["b", "a"], "targets": {"a": "2030-03-01"}}, method="put")
    assert r.status_code == 200, r.content
    body = r.json()
    assert body["sharing"] == "target" and body["scheduled"] == 5 and body["unscheduled"] == 0
    assert [m["slug"] for m in body["materials"]] == ["b", "a"] and body["materials"][1]["target"] == "2030-03-01"
    assert tables.materials.first(slug="a").plan_target == date(2030, 3, 1)
    assert [m for _, m, _ in schedule()] == ["a", "a", "a", "b", "b"]

    assert post(c, "/api/schedule/settings/", {"sharing": "random"}, method="put").status_code == 400
    assert "Unknown study material" in post(c, "/api/schedule/preview/", {"order": ["zzz"]}).json()["detail"]
    assert post(c, "/api/schedule/preview/", {"targets": {"a": "soon"}}).status_code == 400
    bad_hours = [{"weekday": 0, "enabled": True, "start": "20:00", "end": "17:00"}]
    assert post(c, "/api/schedule/settings/", {"hours": bad_hours}, method="put").status_code == 400

    assert post(c, "/api/schedule/settings/", {"targets": {"a": None}}, method="put").status_code == 200
    assert tables.materials.first(slug="a").plan_target is None

    add_material("c", 1, timezone.now())
    before = placed()
    r = post(c, "/api/schedule/regenerate/", {"keep_scheduled": True})
    assert r.status_code == 200 and r.json()["scheduled"] == 1
    assert {k: v for k, v in placed().items() if k[0] != "c"} == before


def test_lessons_placed_by_hand_can_be_rescheduled_too(scheduled):
    now = at(MONDAY, "08:00")
    plan.move("a", "c3", MONDAY, "14:30", at=now)  # pinned, outside the study hours
    plan.regenerate(at=now)
    assert placed()[("a", "c3")] == ("Mon 14:30", True)  # kept by default
    plan.regenerate(at=now, include_pinned=True)
    assert placed()[("a", "c3")] == ("Tue 18:00", False)  # planned again, pin removed
    assert [(t, m, c) for t, m, c in schedule()] == [
        ("Mon 17:00", "a", "c1"),
        ("Mon 18:00", "b", "c1"),
        ("Mon 19:00", "a", "c2"),
        ("Tue 17:00", "b", "c2"),
        ("Tue 18:00", "a", "c3"),
    ]


def test_reschedule_only_the_chosen_materials(scheduled):
    now = at(MONDAY, "08:00")
    add_material("c", 2, at(MONDAY, "00:00") - timedelta(days=1))
    before = placed()
    plan.regenerate(at=now, materials=["a", "b"])  # c is left out: it stays unscheduled
    assert placed() == before and plan.unscheduled_count() == 2
    plan.regenerate(at=now, materials=["c"])  # a and b stay exactly where they are; c fills free slots
    after = placed()
    assert {k: v for k, v in after.items() if k[0] != "c"} == before
    assert after[("c", "c1")] == ("Tue 19:00", False) and after[("c", "c2")] == ("Wed 17:00", False)


def test_schedule_settings_api_materials_and_pinned(client_logged_in, scheduled, monkeypatch):
    monkeypatch.setattr(plan, "now", lambda: at(MONDAY, "08:00"))
    c = client_logged_in
    plan.move("a", "c3", MONDAY, "14:30", at=at(MONDAY, "08:00"))
    body = c.get("/api/schedule/settings/").json()
    assert {m["slug"]: m["pinned"] for m in body["materials"]} == {"a": 1, "b": 0}
    assert "Unknown study material" in post(c, "/api/schedule/preview/", {"materials": ["zzz"]}).json()["detail"]

    r = post(c, "/api/schedule/settings/", {"materials": ["b"], "include_pinned": True}, method="put")
    assert r.status_code == 200, r.content
    assert placed()[("a", "c3")] == ("Mon 14:30", True)  # a was not chosen
    r = post(c, "/api/schedule/settings/", {"materials": ["a", "b"], "include_pinned": True}, method="put")
    assert r.status_code == 200 and placed()[("a", "c3")][1] is False
