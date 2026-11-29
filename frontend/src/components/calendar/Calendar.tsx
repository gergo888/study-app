"use client";

import { useMemo, useState } from "react";

import { ErrorAlert, Loader } from "@/components/common/ui";
import { useSchedule } from "@/lib/queries";
import { useToast } from "@/lib/toast";
import type { Session, StudyHours } from "@/lib/types";

import { useScheduleActions } from "./actions";
import { addDays, fmt, isoDate, monthGrid, PALETTE, shift, startOfWeek, toMinutes, View, viewRange, viewTitle, VIEWS, weekday, WEEKDAYS } from "./dates";
import { LessonDialog, LessonInfo } from "./LessonDialog";
import { ScheduleModal } from "./ScheduleModal";

const HOUR_PX = 56;
const SNAP_MIN = 30; // drag & drop granularity

type Nav = (view: View, date: string) => void;

/** Drag & drop and click handling shared by the day/week grid and the month view. */
interface Interact {
  now: string;
  open: (s: Session) => void;
  dragging: Session | null;
  startDrag: (s: Session, e: React.DragEvent) => void;
  endDrag: () => void;
  /** Dropped on another lesson → swap; on free space → move to date + start. */
  drop: (date: string, start: string, onto: Session | null) => void;
}

const keyOf = (s: { material: string; chapter: string }) => `${s.material}/${s.chapter}`;
const hhmm = (min: number) => `${String(Math.floor(min / 60)).padStart(2, "0")}:${String(min % 60).padStart(2, "0")}`;

function byDate(sessions: Session[]): Map<string, Session[]> {
  const m = new Map<string, Session[]>();
  for (const s of sessions) m.set(s.date, [...(m.get(s.date) ?? []), s]);
  return m;
}

/** "done" (learned), "missed" (its time has passed, not learned) or "" (upcoming). */
function sessionState(s: Session, now: string): string {
  if (s.status === "learned") return "done";
  return `${s.date}T${s.end}` <= now ? "missed" : "";
}

const movable = (s: Session, now: string) => sessionState(s, now) === "";

function lessonInfo(s: Session): LessonInfo {
  return { ...s, date: s.date, start: s.start, end: s.end };
}

/** The lesson under the pointer during a drop (another lesson → swap). */
function lessonAt(e: React.DragEvent, sessions: Session[]): Session | null {
  const el = (e.target as HTMLElement).closest<HTMLElement>("[data-lesson]");
  return el ? (sessions.find((s) => keyOf(s) === el.dataset.lesson) ?? null) : null;
}

function SessionBlock({ s, ix, style }: { s: Session; ix: Interact; style?: React.CSSProperties }) {
  const state = sessionState(s, ix.now);
  const canDrag = movable(s, ix.now);
  return (
    <button
      type="button"
      data-lesson={keyOf(s)}
      className={`cal-event cal-c${s.color % PALETTE} ${state} ${ix.dragging && keyOf(ix.dragging) === keyOf(s) ? "dragging" : ""}`}
      style={style}
      title={`${s.start}–${s.end} · ${s.material_title}: ${s.code ? s.code + " " : ""}${s.title}${canDrag ? "\nDrag to move, or drop onto another lesson to swap." : ""}`}
      draggable={canDrag}
      onDragStart={(e) => ix.startDrag(s, e)}
      onDragEnd={ix.endDrag}
      onClick={() => ix.open(s)}
    >
      <span className="cal-event-time">
        {s.start}–{s.end}
        {s.pinned && <i className="bi bi-pin-angle-fill ms-1" title="Placed by hand" />}
        {state === "done" && <i className="bi bi-check-circle-fill ms-1" />}
        {state === "missed" && <i className="bi bi-exclamation-circle ms-1" />}
      </span>
      <span className="cal-event-title">{s.title}</span>
      <span className="cal-event-sub">{s.material_title}</span>
    </button>
  );
}

/** Day and week views: one column per day, hours top to bottom, study hours shaded. */
function TimeGrid({ days, sessions, hours, today, ix, nav }: { days: string[]; sessions: Session[]; hours: StudyHours[]; today: string; ix: Interact; nav: Nav }) {
  const map = byDate(sessions);
  const [hint, setHint] = useState<{ date: string; min: number } | null>(null);
  const [grab, setGrab] = useState(0); // pointer offset inside the dragged block, in px
  const [from, to] = useMemo(() => {
    const starts = [...hours.filter((h) => h.enabled).map((h) => toMinutes(h.start)), ...sessions.map((s) => toMinutes(s.start))];
    const ends = [...hours.filter((h) => h.enabled).map((h) => toMinutes(h.end)), ...sessions.map((s) => toMinutes(s.end))];
    if (!starts.length) return [16, 21];
    return [Math.max(0, Math.floor(Math.min(...starts) / 60) - 1), Math.min(24, Math.ceil(Math.max(...ends) / 60) + 1)];
  }, [hours, sessions]);
  const top = (min: number) => ((min - from * 60) / 60) * HOUR_PX;
  const nowMin = toMinutes(ix.now.slice(11));
  const length = ix.dragging ? toMinutes(ix.dragging.end) - toMinutes(ix.dragging.start) : 60;

  /** Snapped start minute for the pointer position in a day column. */
  const minuteAt = (e: React.DragEvent) => {
    const rect = (e.currentTarget as HTMLElement).getBoundingClientRect();
    const raw = from * 60 + ((e.clientY - rect.top - grab) / HOUR_PX) * 60;
    const snapped = Math.round(raw / SNAP_MIN) * SNAP_MIN;
    return Math.min(Math.max(snapped, 0), 24 * 60 - length);
  };

  const startDrag = (s: Session, e: React.DragEvent) => {
    setGrab(e.clientY - (e.currentTarget as HTMLElement).getBoundingClientRect().top);
    ix.startDrag(s, e);
  };
  const gridIx: Interact = { ...ix, startDrag };

  return (
    <div className="cal-scroll">
      <div className="cal-timegrid" style={{ "--days": days.length } as React.CSSProperties}>
        <div className="cal-corner" />
        {days.map((d) => (
          <button key={d} className={`cal-dayhead ${d === today ? "today" : ""}`} onClick={() => nav("day", d)}>
            <span>{WEEKDAYS[weekday(d)]}</span>
            <strong>{fmt(d, { day: "numeric" })}</strong>
          </button>
        ))}
        <div className="cal-hours" style={{ height: (to - from) * HOUR_PX }}>
          {Array.from({ length: to - from }, (_, i) => (
            <div key={i} className="cal-hour-label" style={{ top: i * HOUR_PX }}>
              {String(from + i).padStart(2, "0")}:00
            </div>
          ))}
        </div>
        {days.map((d) => {
          const h = hours[weekday(d)];
          return (
            <div
              key={d}
              className={`cal-daycol ${d === today ? "today" : ""}`}
              style={{ height: (to - from) * HOUR_PX }}
              onDragOver={(e) => {
                if (!ix.dragging) return;
                e.preventDefault();
                const onto = lessonAt(e, sessions);
                setHint(onto ? null : { date: d, min: minuteAt(e) });
              }}
              onDragLeave={(e) => {
                if (!(e.currentTarget as HTMLElement).contains(e.relatedTarget as Node)) setHint(null);
              }}
              onDrop={(e) => {
                e.preventDefault();
                setHint(null);
                const onto = lessonAt(e, sessions);
                ix.drop(d, hhmm(minuteAt(e)), onto);
              }}
            >
              {h?.enabled && (
                <div className="cal-avail" style={{ top: top(toMinutes(h.start)), height: top(toMinutes(h.end)) - top(toMinutes(h.start)) }} />
              )}
              {(map.get(d) ?? []).map((s) => (
                <SessionBlock
                  key={keyOf(s)}
                  s={s}
                  ix={gridIx}
                  style={{ top: top(toMinutes(s.start)) + 2, height: top(toMinutes(s.end)) - top(toMinutes(s.start)) - 4 }}
                />
              ))}
              {hint?.date === d && ix.dragging && (
                <div className="cal-drop-hint" style={{ top: top(hint.min) + 2, height: (length / 60) * HOUR_PX - 4 }}>
                  {hhmm(hint.min)}–{hhmm(hint.min + length)}
                </div>
              )}
              {d === today && nowMin >= from * 60 && nowMin <= to * 60 && <div className="cal-now" style={{ top: top(nowMin) }} />}
            </div>
          );
        })}
      </div>
    </div>
  );
}

function MonthView({ date, sessions, today, ix, nav }: { date: string; sessions: Session[]; today: string; ix: Interact; nav: Nav }) {
  const map = byDate(sessions);
  const month = date.slice(0, 7);
  const [over, setOver] = useState<string | null>(null);
  return (
    <div className="cal-month">
      {WEEKDAYS.map((w) => (
        <div key={w} className="cal-month-head">
          {w}
        </div>
      ))}
      {monthGrid(date)
        .flat()
        .map((d) => {
          const list = map.get(d) ?? [];
          return (
            <div
              key={d}
              className={`cal-month-cell ${d.slice(0, 7) !== month ? "outside" : ""} ${d === today ? "today" : ""} ${over === d ? "drop-over" : ""}`}
              onDragOver={(e) => {
                if (!ix.dragging) return;
                e.preventDefault();
                setOver(d);
              }}
              onDragLeave={(e) => {
                if (!(e.currentTarget as HTMLElement).contains(e.relatedTarget as Node)) setOver(null);
              }}
              onDrop={(e) => {
                e.preventDefault();
                setOver(null);
                if (ix.dragging) ix.drop(d, ix.dragging.start, lessonAt(e, sessions)); // same time on the new day
              }}
            >
              <button className="cal-month-day" onClick={() => nav("day", d)}>
                {fmt(d, { day: "numeric" })}
              </button>
              {list.slice(0, 3).map((s) => (
                <button
                  type="button"
                  key={keyOf(s)}
                  data-lesson={keyOf(s)}
                  className={`cal-chip cal-c${s.color % PALETTE} ${sessionState(s, ix.now)}`}
                  title={`${s.start}–${s.end} · ${s.material_title}: ${s.title}`}
                  draggable={movable(s, ix.now)}
                  onDragStart={(e) => ix.startDrag(s, e)}
                  onDragEnd={ix.endDrag}
                  onClick={() => ix.open(s)}
                >
                  <span className="cal-chip-time">{s.start}</span> {s.pinned && <i className="bi bi-pin-angle-fill" />} {s.title}
                </button>
              ))}
              {list.length > 3 && (
                <button className="cal-more" onClick={() => nav("day", d)}>
                  +{list.length - 3} more
                </button>
              )}
            </div>
          );
        })}
    </div>
  );
}

function YearView({ date, sessions, today, nav }: { date: string; sessions: Session[]; today: string; nav: Nav }) {
  const counts = new Map<string, number>();
  for (const s of sessions) counts.set(s.date, (counts.get(s.date) ?? 0) + 1);
  const year = date.slice(0, 4);
  return (
    <div className="row g-3">
      {Array.from({ length: 12 }, (_, m) => {
        const first = `${year}-${String(m + 1).padStart(2, "0")}-01`;
        const monthTotal = [...counts].filter(([d]) => d.startsWith(first.slice(0, 7))).reduce((n, [, c]) => n + c, 0);
        return (
          <div key={m} className="col-12 col-sm-6 col-lg-4 col-xxl-3">
            <div className="cal-mini">
              <button className="cal-mini-title" onClick={() => nav("month", first)}>
                {fmt(first, { month: "long" })}
                <span className="text-secondary fw-normal ms-2 small">{monthTotal ? `${monthTotal} lessons` : ""}</span>
              </button>
              <div className="cal-mini-grid">
                {WEEKDAYS.map((w) => (
                  <span key={w} className="cal-mini-head">
                    {w[0]}
                  </span>
                ))}
                {monthGrid(first)
                  .flat()
                  .map((d) =>
                    d.slice(0, 7) !== first.slice(0, 7) ? (
                      <span key={d} />
                    ) : (
                      <button
                        key={d}
                        className={`cal-mini-day lvl-${Math.min(3, counts.get(d) ?? 0)} ${d === today ? "today" : ""}`}
                        title={`${fmt(d, { month: "short", day: "numeric" })}: ${counts.get(d) ?? 0} lesson(s)`}
                        onClick={() => nav("day", d)}
                      >
                        {Number(d.slice(8))}
                      </button>
                    ),
                  )}
              </div>
            </div>
          </div>
        );
      })}
    </div>
  );
}

export function Calendar({ view, date, nav }: { view: View; date: string; nav: Nav }) {
  const toast = useToast();
  const actions = useScheduleActions();
  const [start, end] = viewRange(view, date);
  const { data, error, isLoading } = useSchedule(start, end);
  const [showSchedule, setShowSchedule] = useState(false);
  const [selected, setSelected] = useState<LessonInfo | null>(null);
  const [dragging, setDragging] = useState<Session | null>(null);
  const today = isoDate(new Date());

  const legend = useMemo(() => {
    const seen = new Map<string, { title: string; color: number }>();
    for (const s of data?.sessions ?? []) if (!seen.has(s.material)) seen.set(s.material, { title: s.material_title, color: s.color });
    return [...seen.values()];
  }, [data]);

  const sessions = data?.sessions ?? [];
  const now = data?.now ?? `${today}T00:00`;
  const days = view === "day" ? [date] : Array.from({ length: 7 }, (_, i) => addDays(startOfWeek(date), i));

  const ix: Interact = {
    now,
    dragging,
    open: (s) => setSelected(lessonInfo(s)),
    startDrag: (s, e) => {
      e.dataTransfer.effectAllowed = "move";
      e.dataTransfer.setData("text/plain", keyOf(s)); // Firefox needs data to start a drag
      setDragging(s);
    },
    endDrag: () => setDragging(null),
    drop: (d, startTime, onto) => {
      const lesson = dragging;
      setDragging(null);
      if (!lesson) return;
      if (onto && keyOf(onto) !== keyOf(lesson)) {
        if (movable(onto, now)) actions.swap(lesson, onto);
        else toast("Only upcoming, unlearned lessons can be swapped", "error");
      } else if (!onto && (d !== lesson.date || startTime !== lesson.start)) {
        actions.move(lesson, d, startTime);
      }
    },
  };

  return (
    <>
      <div className="cal-toolbar">
        <div className="d-flex align-items-center gap-1">
          <button className="btn btn-sm btn-light" onClick={() => nav(view, shift(view, date, -1))} aria-label="Previous">
            <i className="bi bi-chevron-left" />
          </button>
          <button className="btn btn-sm btn-light" onClick={() => nav(view, today)}>
            Today
          </button>
          <button className="btn btn-sm btn-light" onClick={() => nav(view, shift(view, date, 1))} aria-label="Next">
            <i className="bi bi-chevron-right" />
          </button>
          <h2 className="h5 mb-0 ms-2">{viewTitle(view, date)}</h2>
        </div>
        <div className="d-flex flex-wrap align-items-center gap-2 ms-auto">
          <div className="seg" role="group" aria-label="Calendar view">
            {VIEWS.map((v) => (
              <button key={v} aria-pressed={v === view} onClick={() => nav(v, date)}>
                {v[0].toUpperCase() + v.slice(1)}
              </button>
            ))}
          </div>
          <button
            className="btn btn-sm btn-primary"
            onClick={() => setShowSchedule(true)}
            title="Study hours, how the materials share them, and a new schedule"
          >
            <i className="bi bi-calendar-check me-1" />
            Reschedule
          </button>
        </div>
      </div>

      {!!data?.unscheduled && (
        <div className="alert alert-warning small d-flex align-items-center gap-2">
          <i className="bi bi-exclamation-triangle" />
          <span>
            {data.unscheduled} lesson{data.unscheduled === 1 ? " is" : "s are"} not scheduled yet (for example from a newly imported material).
          </span>
          <button className="btn btn-sm btn-warning ms-auto text-nowrap" onClick={() => setShowSchedule(true)}>
            Schedule…
          </button>
        </div>
      )}

      {legend.length > 0 && (
        <div className="cal-legend">
          {legend.map((l) => (
            <span key={l.title} className={`cal-c${l.color % PALETTE}`}>
              <i className="cal-dot" />
              {l.title}
            </span>
          ))}
          <span className="ms-auto">
            <i className="bi bi-pin-angle-fill me-1" />
            placed by hand
          </span>
          <span>
            <i className="bi bi-check-circle-fill me-1" />
            learned
          </span>
          <span>
            <i className="bi bi-exclamation-circle me-1" />
            missed
          </span>
        </div>
      )}

      <ErrorAlert error={error} />
      {isLoading && !data ? (
        <Loader />
      ) : (
        data && (
          <div className={`card cal-card ${actions.busy ? "busy" : ""}`}>
            {(view === "day" || view === "week") && <TimeGrid days={days} sessions={sessions} hours={data.hours} today={today} ix={ix} nav={nav} />}
            {view === "month" && <MonthView date={date} sessions={sessions} today={today} ix={ix} nav={nav} />}
            {view === "year" && (
              <div className="card-body">
                <YearView date={date} sessions={sessions} today={today} nav={nav} />
              </div>
            )}
            {view === "day" && !sessions.length && <div className="empty-state py-4">No lessons on this day.</div>}
          </div>
        )
      )}

      {(view === "day" || view === "week" || view === "month") && sessions.length > 0 && (
        <div className="small text-secondary mt-2">
          <i className="bi bi-hand-index me-1" />
          Click a lesson to move or swap it, or drag it {view === "month" ? "to another day" : "to a new time"} — drop it onto another lesson to swap the two.
        </div>
      )}

      <ScheduleModal show={showSchedule} onHide={() => setShowSchedule(false)} />
      <LessonDialog lesson={selected} onHide={() => setSelected(null)} />
    </>
  );
}
