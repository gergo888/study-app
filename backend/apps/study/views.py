import dataclasses
from datetime import date

from django.http import Http404
from rest_framework import serializers
from rest_framework.response import Response
from rest_framework.views import APIView

from apps.content import repository, serializers as out, sync
from apps.core import tables
from apps.core.csvstore import utcnow
from apps.materials import services as material_services

from . import plan as plan_service
from . import services, srs, stats

MODES = ("flashcards", "quiz", "write")


def _chapter_items(slug: str, key: str, mode: str, point_filter: set[str] | None) -> list[dict]:
    sync.ensure_indexed(slug, key)
    chapter = material_services.get_chapter(slug, key)
    summary = repository.load(slug, key, "summary").doc
    if summary is None:
        return []
    points = {p.key: (s, p) for s, p in summary.all_points()}
    order = {k: i for i, k in enumerate(points)}
    base = {"material": slug, "chapter": key, "chapter_title": chapter.title}

    def point_info(pk: str) -> dict:
        s_p = points.get(pk)
        if not s_p:
            return {"point_title_en": pk, "point_title_hu": pk, "section_en": "", "section_hu": ""}
        s, p = s_p
        return {"point_title_en": p.title_en, "point_title_hu": p.title_hu, "section_en": s.heading_en, "section_hu": s.heading_hu}

    items: list[dict] = []
    if mode == "write":
        for pk, (s, p) in points.items():
            if point_filter is None or pk in point_filter:
                items.append({**base, "kind": "write", "key": pk, "point_key": pk, **point_info(pk), "data": out.point_json(slug, key, p)})
        return items

    kind = "flashcards" if mode == "flashcards" else "quiz"
    card_kind = "flashcard" if mode == "flashcards" else "quiz"
    doc = repository.load(slug, key, kind).doc
    if doc is None:
        return []
    states = out.card_states(slug, key, card_kind)
    entries = doc.cards if kind == "flashcards" else doc.questions
    for e in sorted(entries, key=lambda e: order.get(e.point_key, 10**6)):
        if point_filter is not None and e.point_key not in point_filter:
            continue
        data = (out.flashcard_json if kind == "flashcards" else out.question_json)(slug, key, e, states.get(e.key))
        items.append({**base, "kind": card_kind, "key": e.key, "point_key": e.point_key, **point_info(e.point_key), "data": data})
    return items


class PracticeSessionView(APIView):
    """GET ?mode=flashcards|quiz|write&material=&chapter=&points=a,b  or  ?due=1[&material=]"""

    def get(self, request):
        q = request.query_params
        if q.get("due") in ("1", "true"):
            now = utcnow()
            material = q.get("material")
            due = [c for c in tables.cards.all() if srs.is_due(c, now) and (not material or c.material == material)]
            due.sort(key=lambda c: c.due)
            limit = int(q.get("limit") or 100)
            items = []
            cache: dict = {}
            for c in due[:limit]:
                ck = (c.material, c.chapter, c.kind)
                if ck not in cache:
                    cache[ck] = {
                        i["key"]: i
                        for i in _chapter_items(c.material, c.chapter, "flashcards" if c.kind == "flashcard" else "quiz", None)
                    }
                item = cache[ck].get(c.card_key)
                if item:
                    items.append(item)
            return Response({"mode": "review", "items": items})

        mode = q.get("mode")
        if mode not in MODES:
            return Response({"detail": f"mode must be one of {MODES}"}, status=400)
        slug, key = q.get("material"), q.get("chapter")
        if not slug or not key:
            return Response({"detail": "material and chapter are required"}, status=400)
        points = {p for p in (q.get("points") or "").split(",") if p} or None
        return Response({"mode": mode, "items": _chapter_items(slug, key, mode, points)})


class AnswerSerializer(serializers.Serializer):
    material = serializers.CharField()
    chapter = serializers.CharField()
    kind = serializers.ChoiceField(choices=["flashcard", "quiz"])
    card_key = serializers.CharField()
    rating = serializers.IntegerField(required=False, min_value=1, max_value=4)
    selected_index = serializers.IntegerField(required=False, min_value=0, max_value=3)
    context = serializers.ChoiceField(choices=["learn", "review"], default="learn")


class AnswerView(APIView):
    def post(self, request):
        ser = AnswerSerializer(data=request.data)
        ser.is_valid(raise_exception=True)
        v = ser.validated_data
        slug, key = v["material"], v["chapter"]
        material_services.get_chapter(slug, key)
        sync.ensure_indexed(slug, key)
        correct_index = None
        if v["kind"] == "quiz":
            doc = repository.load(slug, key, "quiz").doc
            q = next((x for x in (doc.questions if doc else []) if x.key == v["card_key"]), None)
            if q is None:
                raise Http404("question not found")
            correct_index = q.correct_index
        try:
            result = services.record_answer(
                slug,
                key,
                v["kind"],
                v["card_key"],
                rating=v.get("rating"),
                selected_index=v.get("selected_index"),
                correct_index=correct_index,
                context=v["context"],
            )
        except ValueError as exc:
            return Response({"detail": str(exc)}, status=400)
        result["correct_index"] = correct_index
        return Response(result)


class PlanView(APIView):
    """Schedule status of one material (the schedule itself is global, see ScheduleView)."""

    def get(self, request, slug):
        material_services.get_material(slug)
        return Response(plan_service.plan_status(slug))


def _schedule_summary() -> dict:
    return {
        "hours": [dataclasses.asdict(h) for h in plan_service.get_hours()],
        "lesson_minutes": plan_service.LESSON_MINUTES,
        "unscheduled": plan_service.unscheduled_count(),
        "today": plan_service.today().isoformat(),
        "now": plan_service.now().strftime("%Y-%m-%dT%H:%M"),
    }


class ScheduleView(APIView):
    """GET ?start=YYYY-MM-DD&end=YYYY-MM-DD → sessions in that range (inclusive) + study hours."""

    def get(self, request):
        try:
            start = date.fromisoformat(request.query_params.get("start", ""))
            end = date.fromisoformat(request.query_params.get("end", ""))
        except ValueError:
            return Response({"detail": "start and end must be dates (YYYY-MM-DD)"}, status=400)
        if end < start or (end - start).days > 400:
            return Response({"detail": "end must be after start, at most 400 days later"}, status=400)
        return Response({**_schedule_summary(), "sessions": plan_service.sessions(start, end)})


class ScheduleRegenerateView(APIView):
    """POST {keep_scheduled?} → reschedule with the saved settings (keep_scheduled: only add new lessons)."""

    def post(self, request):
        try:
            result = plan_service.regenerate(keep_scheduled=bool(request.data.get("keep_scheduled", False)))
        except ValueError as exc:
            return Response({"detail": str(exc)}, status=400)
        return Response({**_schedule_summary(), **result})


class ScheduleSettingsView(APIView):
    """The Schedule dialog: study hours, sharing rule, material order and target dates.

    GET → the saved settings; PUT {hours?, sharing?, order?, targets?, keep_scheduled?} saves them
    and regenerates the schedule.
    """

    def get(self, request):
        return Response({**_schedule_summary(), **plan_service.settings_summary()})

    def put(self, request):
        try:
            result = plan_service.save_settings(request.data)
        except ValueError as exc:
            return Response({"detail": str(exc)}, status=400)
        return Response({**_schedule_summary(), **plan_service.settings_summary(), **result})


class SchedulePreviewView(APIView):
    """POST the dialog's unsaved settings → per material, when its lessons would be scheduled. Writes nothing."""

    def post(self, request):
        try:
            return Response(plan_service.preview(request.data))
        except ValueError as exc:
            return Response({"detail": str(exc)}, status=400)


class MoveSerializer(serializers.Serializer):
    date = serializers.DateField()
    start = serializers.RegexField(plan_service.TIME_RE)


class SessionView(APIView):
    """One lesson's slot: PUT {date, start} places it by hand; PATCH {pinned: false} releases it."""

    def put(self, request, slug, key):
        ser = MoveSerializer(data=request.data)
        ser.is_valid(raise_exception=True)
        try:
            plan_service.move(slug, key, ser.validated_data["date"], ser.validated_data["start"])
        except ValueError as exc:
            return Response({"detail": str(exc)}, status=400)
        return Response(_schedule_summary())

    def patch(self, request, slug, key):
        if request.data.get("pinned") is not False:
            return Response({"detail": "only {\"pinned\": false} is supported"}, status=400)
        try:
            plan_service.unpin(slug, key)
        except ValueError as exc:
            return Response({"detail": str(exc)}, status=400)
        return Response(_schedule_summary())


class LessonRefSerializer(serializers.Serializer):
    material = serializers.CharField()
    chapter = serializers.CharField()


class SwapSerializer(serializers.Serializer):
    a = LessonRefSerializer()
    b = LessonRefSerializer()


class SwapView(APIView):
    def post(self, request):
        ser = SwapSerializer(data=request.data)
        ser.is_valid(raise_exception=True)
        a, b = ser.validated_data["a"], ser.validated_data["b"]
        try:
            plan_service.swap((a["material"], a["chapter"]), (b["material"], b["chapter"]))
        except ValueError as exc:
            return Response({"detail": str(exc)}, status=400)
        return Response(_schedule_summary())


class StudyHourSerializer(serializers.Serializer):
    weekday = serializers.IntegerField(min_value=0, max_value=6)
    enabled = serializers.BooleanField()
    start = serializers.RegexField(plan_service.TIME_RE)
    end = serializers.RegexField(plan_service.TIME_RE)


class StudyHoursView(APIView):
    def get(self, request):
        return Response(_schedule_summary())

    def put(self, request):
        """Save the study hours and regenerate the schedule with them."""
        ser = StudyHourSerializer(data=request.data.get("hours"), many=True)
        ser.is_valid(raise_exception=True)
        try:
            plan_service.set_hours(ser.validated_data)
            result = plan_service.regenerate()
        except ValueError as exc:
            return Response({"detail": str(exc)}, status=400)
        return Response({**_schedule_summary(), **result})


class DashboardView(APIView):
    def get(self, request):
        data = stats.dashboard()
        nexts = []
        for m in tables.materials.all():
            st = plan_service.plan_status(m.slug)
            if st["next_chapter"]:
                c = material_services.get_chapter(m.slug, st["next_chapter"])
                nexts.append(
                    {
                        "material": m.slug,
                        "material_title": m.title,
                        "chapter": c.key,
                        "code": c.code,
                        "title": c.title,
                        "status": c.status,
                        "scheduled_date": st["items"].get(c.key),
                        "scheduled_time": st["times"].get(c.key),
                        "behind": st["behind"],
                        "learned": st["learned"],
                        "total": st["total"],
                    }
                )
        data["continue"] = nexts
        data["today"] = plan_service.today().isoformat()
        return Response(data)
