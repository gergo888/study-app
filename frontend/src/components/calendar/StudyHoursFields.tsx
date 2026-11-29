"use client";

import type { StudyHours } from "@/lib/types";

import { toMinutes, WEEKDAYS } from "./dates";

export const DEFAULT_HOURS: Omit<StudyHours, "weekday"> = { enabled: true, start: "17:00", end: "20:00" };

/** Lessons that fit into one weekday's study hours. */
export function lessonsPerDay(r: StudyHours, lessonMinutes: number): number {
  return r.enabled ? Math.max(0, Math.floor((toMinutes(r.end) - toMinutes(r.start)) / lessonMinutes)) : 0;
}

/** Enabled weekdays too short for one lesson (the hours can't be saved then). */
export function invalidDays(rows: StudyHours[], lessonMinutes: number): StudyHours[] {
  return rows.filter((r) => r.enabled && lessonsPerDay(r, lessonMinutes) < 1);
}

/** "Every day 17:00–20:00 · 21 lessons/week" */
export function hoursSummary(rows: StudyHours[], lessonMinutes: number): string {
  const on = rows.filter((r) => r.enabled);
  const perWeek = rows.reduce((n, r) => n + lessonsPerDay(r, lessonMinutes), 0);
  const sameTimes = on.length > 0 && on.every((r) => r.start === on[0].start && r.end === on[0].end);
  const days = on.length === 7 ? "Every day" : on.map((r) => WEEKDAYS[r.weekday]).join(", ");
  const when = !on.length ? "No study days" : sameTimes ? `${days} ${on[0].start}–${on[0].end}` : `${days} (different hours)`;
  return `${when} · ${perWeek} lesson${perWeek === 1 ? "" : "s"}/week`;
}

/** Per-weekday study hours: on/off switch, from, to, and how many lessons fit. */
export function StudyHoursFields({
  rows,
  onChange,
  lessonMinutes,
}: {
  rows: StudyHours[];
  onChange: (rows: StudyHours[]) => void;
  lessonMinutes: number;
}) {
  const set = (day: number, patch: Partial<StudyHours>) => onChange(rows.map((r) => (r.weekday === day ? { ...r, ...patch } : r)));
  const invalid = invalidDays(rows, lessonMinutes);
  const perWeek = rows.reduce((n, r) => n + lessonsPerDay(r, lessonMinutes), 0);
  return (
    <>
      <div className="hours-grid">
        {rows.map((r) => {
          const n = lessonsPerDay(r, lessonMinutes);
          return (
            <div key={r.weekday} className={`hours-row ${r.enabled ? "" : "off"}`}>
              <div className="form-check form-switch m-0">
                <input
                  id={`day-${r.weekday}`}
                  className="form-check-input"
                  type="checkbox"
                  role="switch"
                  checked={r.enabled}
                  onChange={(e) => set(r.weekday, { enabled: e.target.checked })}
                />
                <label className="form-check-label fw-semibold" htmlFor={`day-${r.weekday}`}>
                  {WEEKDAYS[r.weekday]}
                </label>
              </div>
              <input
                type="time"
                className="form-control form-control-sm"
                aria-label={`${WEEKDAYS[r.weekday]} from`}
                value={r.start}
                disabled={!r.enabled}
                onChange={(e) => set(r.weekday, { start: e.target.value })}
              />
              <span className="text-secondary">–</span>
              <input
                type="time"
                className="form-control form-control-sm"
                aria-label={`${WEEKDAYS[r.weekday]} to`}
                value={r.end}
                disabled={!r.enabled}
                onChange={(e) => set(r.weekday, { end: e.target.value })}
              />
              <span className={`small text-nowrap ${r.enabled && n < 1 ? "text-danger" : "text-secondary"}`}>
                {r.enabled ? `${n} lesson${n === 1 ? "" : "s"}` : "off"}
              </span>
            </div>
          );
        })}
      </div>
      <div className="d-flex flex-wrap align-items-center gap-2 small text-secondary mt-2">
        <span>
          {perWeek} lessons per week
          {invalid.length > 0 && (
            <span className="text-danger"> · {invalid.map((r) => WEEKDAYS[r.weekday]).join(", ")}: at least {lessonMinutes} minutes needed</span>
          )}
        </span>
        <button type="button" className="btn btn-link btn-sm p-0 ms-auto" onClick={() => onChange(rows.map((r) => ({ ...r, ...DEFAULT_HOURS })))}>
          Reset to every day 17:00–20:00
        </button>
      </div>
    </>
  );
}
