"use client";

import { useQueryClient } from "@tanstack/react-query";
import { useEffect, useState } from "react";
import Modal from "react-bootstrap/Modal";

import { ErrorAlert, Loader } from "@/components/common/ui";
import { api } from "@/lib/api";
import { useSchedulePreview } from "@/lib/queries";
import { useToast } from "@/lib/toast";
import type { PreviewMaterial, SaveScheduleResult, ScheduleDraft, ScheduleSettings, Sharing } from "@/lib/types";

import { fmt, PALETTE } from "./dates";
import { hoursSummary, invalidDays, StudyHoursFields } from "./StudyHoursFields";

const RULES: { id: Sharing; label: string; text: string; icon: string }[] = [
  { id: "alternate", label: "Alternate", text: "Take turns slot by slot, so every material moves forward in parallel.", icon: "bi-shuffle" },
  { id: "sequential", label: "One after another", text: "Finish one material, then start the next, in the order below.", icon: "bi-list-ol" },
  {
    id: "target",
    label: "Earliest target first",
    text: "Materials with an exam or target date go first, the nearest date first; the others take turns after them.",
    icon: "bi-flag",
  },
  {
    id: "proportional",
    label: "Finish together",
    text: "Share the slots in proportion to the remaining lessons, so all materials finish around the same date.",
    icon: "bi-distribute-horizontal",
  },
];

const ORDER_HINT: Record<Sharing, string> = {
  alternate: "Turn order",
  sequential: "Order — the first one is studied first",
  target: "Target dates — materials without one take turns after the others, in this order",
  proportional: "Materials",
};

const day = (iso: string) => fmt(iso, { year: "numeric", month: "short", day: "numeric" });

function useDebounced<T>(value: T, ms: number): T {
  const [v, setV] = useState(value);
  useEffect(() => {
    const t = setTimeout(() => setV(value), ms);
    return () => clearTimeout(t);
  }, [value, ms]);
  return v;
}

function fromSettings(s: ScheduleSettings): ScheduleDraft {
  return {
    hours: s.hours,
    sharing: s.sharing,
    order: s.materials.map((m) => m.slug),
    targets: Object.fromEntries(s.materials.map((m) => [m.slug, m.target])),
    keep_scheduled: false,
    materials: s.materials.filter((m) => m.unlearned > 0).map((m) => m.slug),
    include_pinned: false,
  };
}

function PreviewText({ p }: { p: PreviewMaterial | undefined }) {
  if (!p?.last) return null;
  return (
    <span className={p.misses_target ? "text-danger" : ""}>
      until {day(p.last)}
      {p.misses_target && p.target && ` · misses the target (${day(p.target)})`}
    </span>
  );
}

/**
 * Schedule dialog: study hours, how the materials share the hours, their order / target dates and
 * a live preview. Opens right after a material's import (``focus``) and from the Reschedule buttons.
 */
export function ScheduleModal({ show, onHide, focus }: { show: boolean; onHide: () => void; focus?: string }) {
  const qc = useQueryClient();
  const toast = useToast();
  const [base, setBase] = useState<ScheduleSettings | null>(null);
  const [draft, setDraft] = useState<ScheduleDraft | null>(null);
  const [editHours, setEditHours] = useState(false);
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState<unknown>(null);

  // Every time the dialog opens: fresh settings, a new draft.
  const open = async () => {
    setBase(null);
    setDraft(null);
    setError(null);
    setEditHours(false);
    try {
      const s = await api<ScheduleSettings>("/schedule/settings/");
      setBase(s);
      setDraft(fromSettings(s));
    } catch (e) {
      setError(e);
    }
  };

  const invalid = draft && base ? invalidDays(draft.hours, base.lesson_minutes) : [];
  const debounced = useDebounced(draft, 300);
  const preview = useSchedulePreview(show && debounced && !invalid.length ? debounced : null);
  const previewOf = (slug: string) => preview.data?.materials.find((m) => m.slug === slug);

  const update = (patch: Partial<ScheduleDraft>) => setDraft((d) => (d ? { ...d, ...patch } : d));

  const save = async () => {
    if (!draft) return;
    setBusy(true);
    setError(null);
    try {
      const res = await api<SaveScheduleResult>("/schedule/settings/", { method: "PUT", body: draft });
      await qc.invalidateQueries();
      toast(
        res.scheduled ? `${res.scheduled} lesson${res.scheduled === 1 ? "" : "s"} scheduled${res.last ? ` · until ${day(res.last)}` : ""}` : "Saved · nothing to schedule",
        "success",
      );
      onHide();
    } catch (e) {
      setError(e);
    } finally {
      setBusy(false);
    }
  };

  const focused = focus ? base?.materials.find((m) => m.slug === focus) : undefined;
  const isNew = !!focused && focused.scheduled === 0 && focused.unscheduled > 0;
  const active = base?.materials.filter((m) => m.unlearned > 0) ?? [];
  const chosen = new Set(draft?.materials ?? []);
  // The order list only shows the materials being rescheduled.
  const bySlug = new Map(active.filter((m) => chosen.has(m.slug)).map((m) => [m.slug, m]));
  const visible = draft?.order.filter((s) => bySlug.has(s)) ?? [];
  const picked = active.filter((m) => chosen.has(m.slug));
  const pinned = picked.reduce((n, m) => n + m.pinned, 0);
  const unscheduled = picked.reduce((n, m) => n + m.unscheduled, 0);
  const canKeep = unscheduled > 0 && picked.some((m) => m.scheduled > 0);
  const pick = (slug: string, on: boolean) =>
    draft && update({ materials: on ? [...draft.materials.filter((s) => s !== slug), slug] : draft.materials.filter((s) => s !== slug) });

  const move = (slug: string, dir: -1 | 1) => {
    if (!draft) return;
    const v = [...visible];
    const i = v.indexOf(slug);
    const j = i + dir;
    if (i < 0 || j < 0 || j >= v.length) return;
    [v[i], v[j]] = [v[j], v[i]];
    update({ order: [...v, ...draft.order.filter((s) => !bySlug.has(s))] });
  };

  return (
    <Modal show={show} onHide={onHide} onShow={open} centered size="lg" scrollable className="sched-modal">
      <Modal.Header closeButton>
        <Modal.Title as="h2" className="h5">
          {isNew ? `Schedule “${focused.title}”` : "Reschedule lessons"}
        </Modal.Title>
      </Modal.Header>
      <Modal.Body>
        <ErrorAlert error={error} />
        {!base || !draft ? (
          !error && <Loader />
        ) : (
          <>
            <p className="small text-secondary">
              {isNew
                ? `${focused.unscheduled} new lesson${focused.unscheduled === 1 ? "" : "s"} to put into your study hours, one per ${base.lesson_minutes} minutes.`
                : `The lessons you choose below are planned again from now on, one per ${base.lesson_minutes} minutes.`}
            </p>

            <section className="sched-section">
              <div className="d-flex flex-wrap align-items-center gap-2">
                <h3 className="sched-h">
                  <i className="bi bi-clock me-1" />
                  Study hours
                </h3>
                <span className="small text-secondary">{hoursSummary(draft.hours, base.lesson_minutes)}</span>
                <button type="button" className="btn btn-sm btn-light ms-auto" aria-expanded={editHours} onClick={() => setEditHours(!editHours)}>
                  {editHours ? "Done" : "Change"}
                </button>
              </div>
              {editHours && (
                <div className="mt-2">
                  <StudyHoursFields rows={draft.hours} onChange={(hours) => update({ hours })} lessonMinutes={base.lesson_minutes} />
                </div>
              )}
            </section>

            {active.length > 0 && (
              <section className="sched-section">
                <h3 className="sched-h">What should be rescheduled?</h3>
                <div className="sched-picks">
                  {active.map((m) => (
                    <label key={m.slug} className={`sched-pick cal-c${m.color % PALETTE} ${chosen.has(m.slug) ? "on" : ""}`}>
                      <input type="checkbox" className="form-check-input" checked={chosen.has(m.slug)} onChange={(e) => pick(m.slug, e.target.checked)} />
                      <i className="cal-dot" />
                      <span className="min-w-0">
                        <span className="d-block fw-semibold text-truncate" title={m.title}>
                          {m.title}
                        </span>
                        <span className="d-block small text-secondary">
                          {m.unlearned} lesson{m.unlearned === 1 ? "" : "s"}
                          {m.unscheduled > 0 && ` · ${m.unscheduled} not scheduled yet`}
                        </span>
                      </span>
                    </label>
                  ))}
                  <label className={`sched-pick ${draft.include_pinned && !draft.keep_scheduled ? "on" : ""} ${!pinned || draft.keep_scheduled ? "off" : ""}`}>
                    <input
                      type="checkbox"
                      className="form-check-input"
                      checked={draft.include_pinned && !draft.keep_scheduled}
                      disabled={!pinned || draft.keep_scheduled}
                      onChange={(e) => update({ include_pinned: e.target.checked })}
                    />
                    <i className="bi bi-pin-angle-fill text-secondary" />
                    <span className="min-w-0">
                      <span className="d-block fw-semibold">Lessons placed by hand</span>
                      <span className="d-block small text-secondary">
                        {pinned
                          ? `${pinned} lesson${pinned === 1 ? "" : "s"} you moved or swapped; ticked: planned again (the 📌 goes)`
                          : "None in the chosen materials"}
                      </span>
                    </span>
                  </label>
                </div>
                {active.some((m) => !chosen.has(m.slug)) && (
                  <div className="small text-secondary mt-2">Materials that are not ticked keep their lessons exactly where they are.</div>
                )}
                {canKeep && (
                  <div className="form-check mt-2">
                    <input
                      id="keep-scheduled"
                      className="form-check-input"
                      type="checkbox"
                      checked={draft.keep_scheduled}
                      onChange={(e) => update({ keep_scheduled: e.target.checked })}
                    />
                    <label className="form-check-label" htmlFor="keep-scheduled">
                      Keep the lessons that are already scheduled; only schedule the {unscheduled} new one{unscheduled === 1 ? "" : "s"}
                    </label>
                    {draft.keep_scheduled && (
                      <div className="small text-secondary mt-1">
                        The new lessons go into the free slots, after the scheduled ones; the sharing rule only decides their order.
                      </div>
                    )}
                  </div>
                )}
              </section>
            )}

            <section className="sched-section">
              <h3 className="sched-h">How should the materials share the hours?</h3>
              {active.length < 2 && (
                <p className="small text-secondary mb-2">
                  {active.length === 1 ? `Only “${active[0].title}” has lessons to schedule now; ` : "No material has lessons to schedule now; "}
                  the rule is used as soon as there are more.
                </p>
              )}
              <div className="sched-rules" role="radiogroup" aria-label="Sharing rule">
                {RULES.map((r) => (
                  <label key={r.id} className={`sched-rule ${draft.sharing === r.id ? "on" : ""}`}>
                    <input type="radio" name="sharing" className="form-check-input" checked={draft.sharing === r.id} onChange={() => update({ sharing: r.id })} />
                    <span>
                      <span className="fw-semibold">
                        <i className={`bi ${r.icon} me-1`} />
                        {r.label}
                      </span>
                      <span className="d-block small text-secondary">{r.text}</span>
                    </span>
                  </label>
                ))}
              </div>
            </section>

            {visible.length > 0 && (
              <section className="sched-section">
                <h3 className="sched-h">{ORDER_HINT[draft.sharing]}</h3>
                <ul className="sched-mats">
                  {visible.map((slug, i) => {
                    const m = bySlug.get(slug)!;
                    return (
                      <li key={slug} className={`cal-c${m.color % PALETTE} ${slug === focus ? "focus" : ""}`}>
                        <i className="cal-dot" />
                        <div className="min-w-0 flex-grow-1" style={{ flexBasis: "12rem" }}>
                          <div className="fw-semibold text-truncate" title={m.title}>
                            {m.title}
                          </div>
                          <div className="small text-secondary">
                            {m.unlearned} lesson{m.unlearned === 1 ? "" : "s"} <PreviewText p={previewOf(slug)} />
                          </div>
                        </div>
                        {draft.sharing === "target" && (
                          <input
                            type="date"
                            className="form-control form-control-sm sched-date"
                            aria-label={`Target date for ${m.title}`}
                            title="Exam or target date (optional)"
                            value={draft.targets[slug] ?? ""}
                            onChange={(e) => update({ targets: { ...draft.targets, [slug]: e.target.value || null } })}
                          />
                        )}
                        {draft.sharing !== "proportional" && visible.length > 1 && (
                          <div className="btn-group btn-group-sm">
                            <button type="button" className="btn btn-light" onClick={() => move(slug, -1)} disabled={i === 0} aria-label={`Move ${m.title} up`}>
                              <i className="bi bi-arrow-up" />
                            </button>
                            <button
                              type="button"
                              className="btn btn-light"
                              onClick={() => move(slug, 1)}
                              disabled={i === visible.length - 1}
                              aria-label={`Move ${m.title} down`}
                            >
                              <i className="bi bi-arrow-down" />
                            </button>
                          </div>
                        )}
                      </li>
                    );
                  })}
                </ul>
              </section>
            )}

          </>
        )}
      </Modal.Body>
      <Modal.Footer>
        <span className="small text-secondary me-auto">
          {preview.isError
            ? preview.error instanceof Error
              ? preview.error.message
              : "No preview"
            : preview.data &&
              `${preview.data.scheduled} lesson${preview.data.scheduled === 1 ? "" : "s"} to schedule${preview.data.last ? ` · all done by ${day(preview.data.last)}` : ""}`}
        </span>
        <button type="button" className="btn btn-light" onClick={onHide} disabled={busy}>
          Cancel
        </button>
        <button type="button" className="btn btn-primary" onClick={save} disabled={busy || !draft || invalid.length > 0}>
          <i className="bi bi-calendar-check me-1" />
          {isNew ? "Schedule" : "Reschedule"}
        </button>
      </Modal.Footer>
    </Modal>
  );
}
