"use client";

import Link from "next/link";
import { useMemo, useState } from "react";

import { isoDate } from "@/components/calendar/dates";
import { ScheduleModal } from "@/components/calendar/ScheduleModal";
import { fmtDate, statusIcon, StatusBadge } from "@/components/common/ui";
import type { Chapter, MaterialDetail } from "@/lib/types";

function ScheduleNote({ material }: { material: MaterialDetail }) {
  const ps = material.plan_status;
  const [show, setShow] = useState(false);
  if (!ps.total) return null; // no chapters yet: nothing to schedule
  return (
    <div className={`alert ${ps.unscheduled ? "alert-warning" : "alert-light border"} small d-flex flex-wrap align-items-center gap-2 mb-3`}>
      <i className="bi bi-calendar3" />
      <span className="min-w-0" style={{ flex: "1 1 18rem" }}>
        {ps.unscheduled
          ? `${ps.unscheduled} chapter${ps.unscheduled === 1 ? " is" : "s are"} not scheduled yet.`
          : "Lessons are scheduled together with your other study materials, one per hour in your study hours."}
      </span>
      <div className="d-flex flex-wrap gap-2 ms-auto">
        <button className={`btn btn-sm ${ps.unscheduled ? "btn-warning" : "btn-light"}`} onClick={() => setShow(true)}>
          <i className="bi bi-calendar-check me-1" />
          {ps.unscheduled ? "Schedule lessons" : "Reschedule"}
        </button>
        <Link href="/calendar" className="btn btn-sm btn-light">
          <i className="bi bi-calendar-week me-1" />
          Open calendar
        </Link>
      </div>
      <ScheduleModal show={show} onHide={() => setShow(false)} focus={material.slug} />
    </div>
  );
}

export function StudyPlan({ material }: { material: MaterialDetail }) {
  const groups = useMemo(() => {
    const out: { title: string; subtitle: string; chapters: Chapter[] }[] = [];
    for (const c of material.chapters) {
      const last = out[out.length - 1];
      if (last && last.title === c.group_title) last.chapters.push(c);
      else out.push({ title: c.group_title, subtitle: c.group_subtitle, chapters: [c] });
    }
    return out;
  }, [material.chapters]);
  const ps = material.plan_status;
  const today = isoDate(new Date());
  const nextLesson = material.chapters
    .filter((c) => c.status !== "learned" && c.scheduled_date && c.scheduled_date >= today)
    .sort((a, b) => `${a.scheduled_date}${a.scheduled_time}`.localeCompare(`${b.scheduled_date}${b.scheduled_time}`))[0];

  return (
    <>
      <div className="row g-3 mb-3">
        <div className="col-sm-4">
          <div className="card h-100">
            <div className="card-body kpi">
              <div className="kpi-top">
                <span className="kpi-icon success">
                  <i className="bi bi-check2-circle" />
                </span>
                Learned
              </div>
              <div className="kpi-value">
                {ps.learned} <span className="fs-6 text-secondary fw-normal">/ {ps.total}</span>
              </div>
              <div className="progress" style={{ height: 6 }}>
                <div className="progress-bar bg-success" style={{ width: `${ps.total ? (ps.learned / ps.total) * 100 : 0}%` }} />
              </div>
            </div>
          </div>
        </div>
        <div className="col-sm-4">
          <div className="card h-100">
            <div className="card-body kpi">
              <div className="kpi-top">
                <span className={`kpi-icon ${ps.on_track ? "success" : "warning"}`}>
                  <i className={`bi ${ps.on_track ? "bi-emoji-smile" : "bi-alarm"}`} />
                </span>
                Schedule
              </div>
              <div className="kpi-value">{!ps.has_plan ? "—" : ps.on_track ? "On track" : `${ps.behind} behind`}</div>
              <div className="kpi-sub">{ps.has_plan ? `${ps.scheduled_by_today} chapters planned up to today` : "No plan yet"}</div>
            </div>
          </div>
        </div>
        <div className="col-sm-4">
          <div className="card h-100">
            <div className="card-body kpi">
              <div className="kpi-top">
                <span className="kpi-icon">
                  <i className="bi bi-calendar-event" />
                </span>
                Next lesson
              </div>
              <div className="kpi-value">
                {nextLesson ? (
                  <>
                    {fmtDate(nextLesson.scheduled_date, { weekday: "short", month: "short", day: "numeric" })}{" "}
                    <span className="fs-6 text-secondary fw-normal">{nextLesson.scheduled_time}</span>
                  </>
                ) : (
                  "—"
                )}
              </div>
              <div className="kpi-sub text-truncate">{nextLesson ? nextLesson.title : `${material.page_count} pages · ${material.chapters_total} chapters`}</div>
            </div>
          </div>
        </div>
      </div>

      <ScheduleNote material={material} />

      <div className="card overflow-hidden">
        {groups.map((g) => {
          const learned = g.chapters.filter((c) => c.status === "learned").length;
          return (
            <div key={g.title + g.chapters[0].key}>
              <div className="lesson-head">
                <span>{g.title}</span>
                <small className="text-truncate">{g.subtitle}</small>
                <span className="ms-auto small text-secondary">
                  {learned}/{g.chapters.length}
                </span>
              </div>
              {g.chapters.map((c) => {
                const si = statusIcon(c.status);
                const overdue = c.scheduled_date && c.scheduled_date < today && c.status !== "learned";
                return (
                  <Link key={c.key} href={`/chapters/${c.material}/${c.key}`} className="plan-row">
                    <span className={`status-ic badge-soft no-dot ${si.cls}`} title={si.label}>
                      <i className={`bi ${si.icon}`} />
                    </span>
                    <span className="code">{c.key}</span>
                    <span className="flex-grow-1 min-w-0">
                      <span className="d-block text-truncate fw-medium">{c.title}</span>
                      <span className="small text-secondary">
                        pp. {c.start_page}–{c.end_page} · {c.pages} pages
                        {c.has_content ? " · summary ready" : ""}
                      </span>
                    </span>
                    {c.scheduled_date && (
                      <span className={`small text-nowrap ${overdue ? "text-danger fw-semibold" : "text-secondary"}`} title="Planned lesson">
                        <i className="bi bi-calendar3 me-1" />
                        {fmtDate(c.scheduled_date)} {c.scheduled_time}
                      </span>
                    )}
                    <span className="d-none d-md-inline">
                      <StatusBadge status={c.status} />
                    </span>
                  </Link>
                );
              })}
            </div>
          );
        })}
        {!groups.length && <div className="empty-state">Import a PDF to build the chapters.</div>}
      </div>
    </>
  );
}
