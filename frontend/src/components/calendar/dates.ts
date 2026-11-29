// Local-date helpers for the calendar. Dates travel as "YYYY-MM-DD" strings in local time
// (never via toISOString, which would shift them through UTC). Weeks start on Monday.

export type View = "day" | "week" | "month" | "year";
export const VIEWS: View[] = ["day", "week", "month", "year"];
export const WEEKDAYS = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"];
export const PALETTE = 6; // material colours: .cal-c0 … .cal-c5 in app.css

export function parseDate(iso: string): Date {
  const [y, m, d] = iso.split("-").map(Number);
  return new Date(y, m - 1, d);
}

export function isoDate(d: Date): string {
  const p = (n: number) => String(n).padStart(2, "0");
  return `${d.getFullYear()}-${p(d.getMonth() + 1)}-${p(d.getDate())}`;
}

export function addDays(iso: string, n: number): string {
  const d = parseDate(iso);
  d.setDate(d.getDate() + n);
  return isoDate(d);
}

/** Mon=0 .. Sun=6, like the backend. */
export function weekday(iso: string): number {
  return (parseDate(iso).getDay() + 6) % 7;
}

export function startOfWeek(iso: string): string {
  return addDays(iso, -weekday(iso));
}

export function startOfMonth(iso: string): string {
  return iso.slice(0, 8) + "01";
}

export function addMonths(iso: string, n: number): string {
  const d = parseDate(startOfMonth(iso));
  d.setMonth(d.getMonth() + n);
  return isoDate(d);
}

export function daysInMonth(iso: string): number {
  const d = parseDate(iso);
  return new Date(d.getFullYear(), d.getMonth() + 1, 0).getDate();
}

/** Monday-based weeks covering a month: [[Mon..Sun], ...]. */
export function monthGrid(iso: string): string[][] {
  const first = startOfMonth(iso);
  const last = addDays(first, daysInMonth(first) - 1);
  const weeks: string[][] = [];
  for (let d = startOfWeek(first); d <= last; d = addDays(d, 7)) {
    weeks.push(Array.from({ length: 7 }, (_, i) => addDays(d, i)));
  }
  return weeks;
}

/** First and last day (inclusive) whose sessions a view needs. */
export function viewRange(view: View, iso: string): [string, string] {
  switch (view) {
    case "day":
      return [iso, iso];
    case "week": {
      const s = startOfWeek(iso);
      return [s, addDays(s, 6)];
    }
    case "month": {
      const weeks = monthGrid(iso);
      return [weeks[0][0], weeks[weeks.length - 1][6]];
    }
    case "year":
      return [`${iso.slice(0, 4)}-01-01`, `${iso.slice(0, 4)}-12-31`];
  }
}

export function shift(view: View, iso: string, dir: 1 | -1): string {
  switch (view) {
    case "day":
      return addDays(iso, dir);
    case "week":
      return addDays(iso, 7 * dir);
    case "month":
      return addMonths(iso, dir);
    case "year":
      return addMonths(iso, 12 * dir);
  }
}

export function fmt(iso: string, opts: Intl.DateTimeFormatOptions): string {
  return parseDate(iso).toLocaleDateString(undefined, opts);
}

export function viewTitle(view: View, iso: string): string {
  switch (view) {
    case "day":
      return fmt(iso, { weekday: "long", year: "numeric", month: "long", day: "numeric" });
    case "week": {
      const [s, e] = viewRange("week", iso);
      const sameYear = s.slice(0, 4) === e.slice(0, 4);
      return `${fmt(s, { month: "short", day: "numeric", ...(sameYear ? {} : { year: "numeric" }) })} – ${fmt(e, {
        month: "short",
        day: "numeric",
        year: "numeric",
      })}`;
    }
    case "month":
      return fmt(iso, { year: "numeric", month: "long" });
    case "year":
      return iso.slice(0, 4);
  }
}

export function toMinutes(hhmm: string): number {
  const [h, m] = hhmm.split(":").map(Number);
  return h * 60 + m;
}
