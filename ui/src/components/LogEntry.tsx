import ReactMarkdown from 'react-markdown';
import remarkGfm from 'remark-gfm';
import type { LogEntry as LogEntryType } from '../types';

interface Props {
  entry: LogEntryType;
}

const TYPE_META: Record<LogEntryType['type'], { icon: string; label: string }> = {
  thinking:  { icon: '🔎', label: 'Analysing'        },
  searching: { icon: '📂', label: 'Searching'         },
  evidence:  { icon: '📋', label: 'Evidence'          },
  grading:   { icon: '⚖️', label: 'Grading'          },
  requery:   { icon: '🔁', label: 'Re-querying'       },
  visual:    { icon: '🖼️', label: 'Visual Analysis'  },
  verdict:   { icon: '✅', label: 'Verdict'           },
  error:     { icon: '⚠️', label: 'Error'            },
};

function trim(content: string, max = 120): string {
  const line = content.split('\n')[0].trim();
  return line.length > max ? line.slice(0, max) + '…' : line;
}

export default function LogEntry({ entry }: Props) {
  const meta = TYPE_META[entry.type] ?? { icon: '•', label: entry.type };
  const isVerdict = entry.type === 'verdict';
  const isEvidence = entry.type === 'evidence';

  if (isVerdict) {
    return (
      <div className="log-entry verdict">
        <div className="verdict-header">
          <span className="entry-icon">{meta.icon}</span>
          <span className="entry-label">{meta.label}</span>
        </div>
        <div className="verdict-body">
          <ReactMarkdown remarkPlugins={[remarkGfm]}>{entry.content}</ReactMarkdown>
        </div>
      </div>
    );
  }

  return (
    <div className={`log-entry ${entry.type}`}>
      <span className="entry-icon">{meta.icon}</span>
      <span className="entry-label">{meta.label}</span>
      <span className="entry-content">
        {isEvidence
          ? <ReactMarkdown>{trim(entry.content)}</ReactMarkdown>
          : trim(entry.content)
        }
      </span>
    </div>
  );
}
