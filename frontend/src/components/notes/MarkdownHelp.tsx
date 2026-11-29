"use client";

import { Md } from "@/components/common/ui";

/** Markdown cheat sheet for the note editors. The right column is rendered like the Preview. */
const ROWS: { src: string; note?: string }[] = [
  { src: "## Heading", note: "# … ###### — larger to smaller" },
  { src: "**bold**, *italic*, ~~struck~~" },
  { src: "`chmod 644 file`", note: "command or code in a sentence" },
  { src: "- item\n- another item" },
  { src: "1. first\n2. second" },
  { src: "- [ ] to do\n- [x] done" },
  { src: "[link text](https://example.com)" },
  { src: "> quoted text" },
  { src: "```\nls -l /etc\n```", note: "code block" },
  { src: "| Mode | Meaning |\n|---|---|\n| 7 | rwx |" },
  { src: "---", note: "horizontal line" },
];

export function MarkdownHelp() {
  return (
    <div className="md-help mb-3">
      <div className="table-responsive">
        <table className="table table-sm mb-2 md-help-table">
          <thead>
            <tr>
              <th>You type</th>
              <th>You get</th>
            </tr>
          </thead>
          <tbody>
            {ROWS.map((r) => (
              <tr key={r.src}>
                <td>
                  <pre className="md-help-src">{r.src}</pre>
                  {r.note && <div className="small text-secondary">{r.note}</div>}
                </td>
                <td className="md-help-out md-body">
                  <Md text={r.src} />
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
      <div className="small text-secondary">
        Leave an empty line between paragraphs — a single line break is joined into the same paragraph. Check the result with{" "}
        <strong>Preview</strong>.
      </div>
    </div>
  );
}

/** The "Help" toggle shown next to Write / Preview. */
export function MarkdownHelpButton({ open, onToggle }: { open: boolean; onToggle: () => void }) {
  return (
    <button
      type="button"
      className={`btn btn-sm btn-outline-secondary text-nowrap flex-shrink-0 ${open ? "active" : ""}`}
      aria-expanded={open}
      onClick={onToggle}
      title="Markdown formatting help"
    >
      <i className="bi bi-question-circle me-1" />
      Help
    </button>
  );
}
