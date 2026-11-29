"use client";

import { useRouter, useSearchParams } from "next/navigation";

import { Calendar } from "@/components/calendar/Calendar";
import { isoDate, View, VIEWS } from "@/components/calendar/dates";

export default function CalendarPage() {
  const params = useSearchParams();
  const router = useRouter();
  const view = (VIEWS as string[]).includes(params.get("view") ?? "") ? (params.get("view") as View) : "week";
  const date = /^\d{4}-\d{2}-\d{2}$/.test(params.get("date") ?? "") ? params.get("date")! : isoDate(new Date());

  return (
    <>
      <div className="mb-3">
        <h1 className="page-title">Calendar</h1>
        <div className="small text-secondary">Your scheduled lessons across all study materials — one lesson per hour in your study hours.</div>
      </div>
      <Calendar view={view} date={date} nav={(v, d) => router.replace(`/calendar?view=${v}&date=${d}`, { scroll: false })} />
    </>
  );
}
