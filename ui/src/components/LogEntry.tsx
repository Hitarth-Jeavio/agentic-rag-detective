import { useState } from "react";
import ReactMarkdown from "react-markdown";
import remarkGfm from "remark-gfm";
import type { LogEntry as LogEntryType } from "../types";

interface Props {
  entry: LogEntryType;
}

const ACTIVITY_META: Partial<
  Record<LogEntryType["type"], { icon: string; label: string }>
> = {
  searching: { icon: "📂", label: "Searching" },
  grading: { icon: "⚖️", label: "Grading" },
  requery: { icon: "🔁", label: "Re-querying" },
  visual: { icon: "🖼️", label: "Visual Analysis" },
  error: { icon: "⚠️", label: "Error" },
};

function trimActivity(content: string, max = 100): string {
  const line = content.split("\n")[0].trim();
  return line.length > max ? line.slice(0, max) + "…" : line;
}

function ThoughtBlock({ content }: { content: string }) {
  const [open, setOpen] = useState(true);
  return (
    <div className="thought-panel">
      <button
        className="thought-panel-header"
        onClick={() => setOpen((o) => !o)}
      >
        <span className="thought-panel-icon">💭</span>
        <span className="thought-panel-title">Detective's Thoughts</span>
        <span className="thought-panel-chevron">{open ? "↥" : "↧"}</span>
      </button>
      {open && (
        <div className="thought-panel-body">
          <div className="thought-content-box">
            <ReactMarkdown remarkPlugins={[remarkGfm]}>{content}</ReactMarkdown>
          </div>
        </div>
      )}
    </div>
  );
}

export default function LogEntry({ entry }: Props) {
  if (entry.type === "evidence") return null;

  if (entry.type === "verdict") {
    return (
      <div className="log-entry verdict">
        <div className="verdict-header">
          <span className="entry-icon">✅</span>
          <span className="entry-label">Verdict</span>
        </div>
        <div className="verdict-body">
          <ReactMarkdown remarkPlugins={[remarkGfm]}>
            {entry.content}
          </ReactMarkdown>
        </div>
      </div>
    );
  }

  if (entry.type === "thinking") {
    return <ThoughtBlock content={entry.content} />;
  }

  const meta = ACTIVITY_META[entry.type] ?? { icon: "•", label: entry.type };
  return (
    <div className={`log-entry activity ${entry.type}`}>
      <span className="entry-icon">{meta.icon}</span>
      <span className="entry-label">{meta.label}</span>
      <span className="entry-content">{trimActivity(entry.content)}</span>
    </div>
  );
}
