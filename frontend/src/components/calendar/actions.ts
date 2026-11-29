"use client";

import { useQueryClient } from "@tanstack/react-query";
import { useState } from "react";

import { api } from "@/lib/api";
import { useToast } from "@/lib/toast";

export type LessonRef = { material: string; chapter: string };

/** Manual schedule changes. Each returns true on success; errors are shown as a toast. */
export function useScheduleActions() {
  const qc = useQueryClient();
  const toast = useToast();
  const [busy, setBusy] = useState(false);

  const run = async (call: () => Promise<unknown>, done: string) => {
    setBusy(true);
    try {
      await call();
      await qc.invalidateQueries(); // calendar, material, chapter and dashboard all show the slot
      toast(done, "success");
      return true;
    } catch (e) {
      toast(e instanceof Error ? e.message : "Could not change the schedule", "error");
      return false;
    } finally {
      setBusy(false);
    }
  };

  return {
    busy,
    /** Place a lesson at a date and time; landing exactly on another lesson's start swaps them. */
    move: (l: LessonRef, date: string, start: string) =>
      run(() => api(`/schedule/sessions/${l.material}/${l.chapter}/`, { method: "PUT", body: { date, start } }), "Lesson moved"),
    swap: (a: LessonRef, b: LessonRef) => run(() => api("/schedule/swap/", { body: { a, b } }), "Lessons swapped"),
    unpin: (l: LessonRef) =>
      run(
        () => api(`/schedule/sessions/${l.material}/${l.chapter}/`, { method: "PATCH", body: { pinned: false } }),
        "The scheduler will place this lesson at the next Regenerate",
      ),
  };
}
