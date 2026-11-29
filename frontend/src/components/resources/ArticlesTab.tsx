"use client";

import { usePathname, useRouter, useSearchParams } from "next/navigation";

import { ErrorAlert, IssueList, Loader } from "@/components/common/ui";
import { useResources } from "@/lib/queries";
import type { ChapterResources, MaterialDetail, ResourceItem, ResourceSection } from "@/lib/types";

const ICON = { article: "bi-file-earmark-text", video: "bi-play-btn" };

/** YouTube video id, for the thumbnail. */
function youtubeId(url: string): string | null {
  const m = url.match(/(?:youtube\.com\/(?:watch\?(?:.*&)?v=|embed\/|shorts\/)|youtu\.be\/)([\w-]{11})/);
  return m ? m[1] : null;
}

function host(url: string): string {
  try {
    return new URL(url).hostname.replace(/^www\./, "");
  } catch {
    return url;
  }
}

function Item({ r, kind }: { r: ResourceItem; kind: ResourceSection["kind"] }) {
  const yt = kind === "video" ? youtubeId(r.url) : null;
  return (
    <li className="res-item">
      {yt && (
        <a href={r.url} target="_blank" rel="noopener noreferrer" className="res-thumb" aria-hidden tabIndex={-1}>
          {/* eslint-disable-next-line @next/next/no-img-element -- external thumbnail, no optimisation needed */}
          <img src={`https://i.ytimg.com/vi/${yt}/mqdefault.jpg`} alt="" loading="lazy" />
          {r.duration && <span className="res-duration">{r.duration}</span>}
        </a>
      )}
      <div className="min-w-0">
        <a href={r.url} target="_blank" rel="noopener noreferrer" className="res-title">
          {r.title}
          <i className="bi bi-box-arrow-up-right ms-1" />
        </a>
        <div className="res-meta">
          <span className="res-score" title="Quality score given by the find-articles skill">
            {r.score}/10
          </span>
          <span>{r.source}</span>
          <span className="text-secondary">{host(r.url)}</span>
          {r.published && <span className="text-secondary">{r.published}</span>}
          {!yt && r.duration && <span className="text-secondary">{r.duration}</span>}
        </div>
        <p className="res-summary">{r.summary}</p>
      </div>
    </li>
  );
}

function Section({ s }: { s: ResourceSection }) {
  return (
    <div className="col-lg-6">
      <div className="card h-100">
        <div className="card-header d-flex align-items-center gap-2">
          <i className={`bi ${ICON[s.kind]}`} />
          <h3 className="h6 mb-0">{s.title}</h3>
          <span className="badge-soft b-muted no-dot ms-auto">{s.items.length}</span>
        </div>
        <div className="card-body">
          {s.items.length ? (
            <ul className="res-list">
              {s.items.map((r) => (
                <Item key={r.url} r={r} kind={s.kind} />
              ))}
            </ul>
          ) : (
            <p className="text-secondary small mb-0">
              {s.lang === "hu" ? "Nincs jó minőségű találat." : "No good result found."}
            </p>
          )}
        </div>
      </div>
    </div>
  );
}

function ChapterView({ slug, res }: { slug: string; res: ChapterResources }) {
  const cmd = `/find-articles ${slug} ${res.chapter}`;
  return (
    <>
      <div className="d-flex flex-wrap align-items-baseline gap-2 mb-3">
        <h2 className="h5 mb-0">
          {res.code && <span className="text-primary me-2">{res.code}</span>}
          {res.title}
        </h2>
        {res.searched && <span className="small text-secondary">searched {res.searched}</span>}
      </div>
      <IssueList issues={res.issues} />
      {!res.exists ? (
        <div className="empty-state">
          <i className="bi bi-search" />
          <div className="mb-2">No articles or videos for this chapter yet.</div>
          <div className="small">
            Let Claude Code find and rate them: <code className="cmd">{cmd}</code>
          </div>
        </div>
      ) : (
        <>
          <div className="row g-3">
            {res.sections.map((s) => (
              <Section key={s.id} s={s} />
            ))}
          </div>
          <div className="small text-secondary mt-3">
            Only results rated 7/10 or better are listed. Search again with <code className="cmd">{cmd}</code>
          </div>
        </>
      )}
    </>
  );
}

export function ArticlesTab({ material }: { material: MaterialDetail }) {
  const { data, error, isLoading } = useResources(material.slug);
  const params = useSearchParams();
  const router = useRouter();
  const pathname = usePathname();

  if (isLoading) return <Loader />;
  if (error || !data) return <ErrorAlert error={error} />;
  if (!data.length) return <div className="empty-state">Import a PDF to build the chapters first.</div>;

  // Selected chapter: ?chapter=…, else the next chapter to study, else the first one.
  const wanted = params.get("chapter") ?? material.plan_status.next_chapter ?? data[0].chapter;
  const res = data.find((c) => c.chapter === wanted) ?? data[0];
  const pick = (key: string) => router.replace(`${pathname}?tab=articles&chapter=${key}`, { scroll: false });

  return (
    <div className="row g-3">
      <div className="col-lg-3">
        <select className="form-select d-lg-none" value={res.chapter} onChange={(e) => pick(e.target.value)} aria-label="Chapter">
          {data.map((c) => (
            <option key={c.chapter} value={c.chapter}>
              {c.code || c.chapter} {c.title} ({c.count})
            </option>
          ))}
        </select>
        <div className="list-group res-chapters d-none d-lg-flex">
          {data.map((c) => (
            <button
              key={c.chapter}
              className={`list-group-item list-group-item-action d-flex align-items-center gap-2 ${c.chapter === res.chapter ? "active" : ""}`}
              onClick={() => pick(c.chapter)}
            >
              <span className="text-truncate">{c.title}</span>
              <span className={`badge-soft no-dot ms-auto ${c.count ? "b-primary" : "b-muted"}`}>{c.exists ? c.count : "–"}</span>
            </button>
          ))}
        </div>
      </div>
      <div className="col-lg-9">
        <ChapterView slug={material.slug} res={res} />
      </div>
    </div>
  );
}
