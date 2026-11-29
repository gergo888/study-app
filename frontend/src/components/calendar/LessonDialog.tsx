"use client";

import Link from "next/link";
import { useState } from "react";
import Modal from "react-bootstrap/Modal";

import { StatusBadge } from "@/components/common/ui";
import { useSchedule } from "@/lib/queries";
import type { ChapterStatus } from "@/lib/types";

import { useScheduleActions } from "./actions";
import { addDays, fmt, isoDate } from "./dates";

/** What the dialog needs to know about a lesson (from a calendar session or a chapter). */
export interface LessonInfo {
  material: string;
  chapter: string;
  title: string;
  material_title?: string;
  status: ChapterStatus;
  date: string | null; // null: not scheduled
  start: string | null;
  end?: string | null;
  pinned: boolean;
}

const SWAP_DAYS = 120; // how far ahead the swap list looks

function Body({ lesson, onDone }: { lesson: LessonInfo; onDone: () => void }) {
  const actions = useScheduleActions();
  const today = isoDate(new Date());
  const [date, setDate] = useState(lesson.date && lesson.date >= today ? lesson.date : today);
  const [start, setStart] = useState(lesson.start ?? "17:00");
  const [swapWith, setSwapWith] = useState("");
  const upcoming = useSchedule(today, addDays(today, SWAP_DAYS), !!lesson.date);
  const now = upcoming.data?.now ?? `${today}T00:00`;
  const self = `${lesson.material}/${lesson.chapter}`;
  const candidates = (upcoming.data?.sessions ?? []).filter(
    (s) => `${s.material}/${s.chapter}` !== self && s.status !== "learned" && `${s.date}T${s.end}` > now,
  );
  const learned = lesson.status === "learned";

  const act = async (ok: Promise<boolean>) => {
    if (await ok) onDone();
  };

  return (
    <>
      <Modal.Body>
        <div className="d-flex flex-wrap align-items-center gap-2 mb-1">
          <StatusBadge status={lesson.status} />
          {lesson.material_title && <span className="small text-secondary">{lesson.material_title}</span>}
        </div>
        <div className="lesson-slot">
          <i className="bi bi-calendar-event" />
          {lesson.date ? (
            <span>
              {fmt(lesson.date, { weekday: "long", month: "long", day: "numeric" })} · {lesson.start}
              {lesson.end ? `–${lesson.end}` : ""}
            </span>
          ) : (
            <span className="text-secondary">Not scheduled yet</span>
          )}
          {lesson.pinned && (
            <span className="badge-soft b-info no-dot" title="Placed by hand: Regenerate keeps it here">
              <i className="bi bi-pin-angle-fill me-1" />
              placed by hand
            </span>
          )}
        </div>

        {learned ? (
          <p className="small text-secondary mb-0">This lesson is learned, so it can&apos;t be moved.</p>
        ) : (
          <>
            <h3 className="h6 mt-3">{lesson.date ? "Move to" : "Schedule at"}</h3>
            <div className="d-flex flex-wrap gap-2">
              <input type="date" className="form-control" style={{ maxWidth: 180 }} value={date} min={today} onChange={(e) => setDate(e.target.value)} aria-label="Date" />
              <input type="time" className="form-control" style={{ maxWidth: 140 }} value={start} step={900} onChange={(e) => setStart(e.target.value)} aria-label="Start time" />
              <button className="btn btn-primary" disabled={actions.busy || !date || !start} onClick={() => act(actions.move(lesson, date, start))}>
                {lesson.date ? "Move" : "Schedule"}
              </button>
            </div>
            <div className="form-text">
              Any time works, also outside your study hours. Picking another lesson&apos;s start time swaps the two. In the calendar you can
              also drag a lesson to a new time or onto another lesson.
            </div>

            {lesson.date && (
              <>
                <h3 className="h6 mt-3">Swap with</h3>
                <div className="d-flex flex-wrap gap-2">
                  <select className="form-select" style={{ flex: "1 1 16rem" }} value={swapWith} onChange={(e) => setSwapWith(e.target.value)} aria-label="Lesson to swap with">
                    <option value="">{upcoming.isLoading ? "Loading…" : candidates.length ? "Choose a lesson…" : "No other upcoming lessons"}</option>
                    {candidates.map((s) => (
                      <option key={`${s.material}/${s.chapter}`} value={`${s.material}/${s.chapter}`}>
                        {fmt(s.date, { weekday: "short", month: "short", day: "numeric" })} {s.start} · {s.title} ({s.material_title})
                      </option>
                    ))}
                  </select>
                  <button
                    className="btn btn-outline-primary"
                    disabled={actions.busy || !swapWith}
                    onClick={() => {
                      const [material, chapter] = swapWith.split("/");
                      act(actions.swap(lesson, { material, chapter }));
                    }}
                  >
                    <i className="bi bi-arrow-left-right me-1" />
                    Swap
                  </button>
                </div>
              </>
            )}

            {lesson.pinned && (
              <div className="mt-3 small">
                <button className="btn btn-sm btn-light" disabled={actions.busy} onClick={() => act(actions.unpin(lesson))}>
                  <i className="bi bi-pin-angle me-1" />
                  Let the scheduler place it
                </button>
                <span className="text-secondary ms-2">It stays here until you regenerate.</span>
              </div>
            )}
          </>
        )}
      </Modal.Body>
      <Modal.Footer>
        <Link className="btn btn-light me-auto" href={`/chapters/${lesson.material}/${lesson.chapter}`}>
          <i className="bi bi-box-arrow-up-right me-1" />
          Open chapter
        </Link>
        <button className="btn btn-light" onClick={onDone}>
          Close
        </button>
      </Modal.Footer>
    </>
  );
}

export function LessonDialog({ lesson, onHide }: { lesson: LessonInfo | null; onHide: () => void }) {
  return (
    <Modal show={!!lesson} onHide={onHide} centered>
      <Modal.Header closeButton>
        <Modal.Title as="h2" className="h5 text-truncate">
          {lesson?.title}
        </Modal.Title>
      </Modal.Header>
      {/* keyed so the form resets for every lesson */}
      {lesson && <Body key={`${lesson.material}/${lesson.chapter}/${lesson.date}/${lesson.start}`} lesson={lesson} onDone={onHide} />}
    </Modal>
  );
}
