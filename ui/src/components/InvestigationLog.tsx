import { useEffect, useRef } from 'react';
import type { DetectiveType, InvestigationState } from '../types';
import LogEntryComponent from './LogEntry';
import VerdictBanner from './VerdictBanner';

interface Props {
  state: InvestigationState;
  onStart: () => void;
  onReset: () => void;
  detective: DetectiveType;
}

const DETECTIVE_META: Record<DetectiveType, { icon: string; name: string; desc: string }> = {
  rookie: {
    icon: '🔦',
    name: 'Classic RAG',
    desc: 'Classic RAG — single query, no verification, no tools.',
  },
  detective: {
    icon: '🕵️',
    name: 'Agentic RAG',
    desc: 'Agentic RAG — decomposes the case, grades evidence, re-queries until sure.',
  },
  visioned: {
    icon: '👁️',
    name: 'Agentic RAG + Vision',
    desc: 'Agentic RAG + Vision — same as Detective plus reads charts and floor plans.',
  },
};

export default function InvestigationLog({ state, onStart, onReset, detective }: Props) {
  const bottomRef = useRef<HTMLDivElement>(null);
  const meta = DETECTIVE_META[detective];

  // auto-scroll as entries come in
  useEffect(() => {
    if (bottomRef.current) {
      bottomRef.current.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
    }
  }, [state.entries.length, state.status]);

  const showReset = state.status === 'done' || state.status === 'error';
  const isRunning = state.status === 'running';

  return (
    <section className="investigation">
      {/* Detective description */}
      <div className="detective-desc">
        <span className="desc-icon">{meta.icon}</span>
        <div className="desc-text">
          <span className="desc-name">{meta.name}</span>
          {/* {meta.desc} */}
        </div>
      </div>

      {/* Controls */}
      <div className="controls">
        <button
          className="start-btn"
          onClick={onStart}
          disabled={isRunning}
        >
          <span>
            {isRunning ? '▶ Investigating…' : '▶ Start Investigation'}
          </span>
        </button>

        {showReset && (
          <button className="reset-btn" onClick={onReset}>
            ↺ Reset
          </button>
        )}

        {state.status !== 'idle' && (
          <span className={`status-badge ${state.status}`}>
            {state.status === 'running' && '● Live'}
            {state.status === 'done'    && '✓ Complete'}
            {state.status === 'error'   && '✗ Error'}
          </span>
        )}
      </div>

      {/* Log */}
      <div className="log-wrapper">
        {state.entries.length === 0 && state.status === 'idle' && (
          <div className="log-empty">
            <span className="empty-icon">🗂️</span>
            <span>Awaiting Investigation</span>
          </div>
        )}

        {state.entries.map(entry => (
          <LogEntryComponent key={entry.id} entry={entry} />
        ))}

        {state.status === 'done' && <VerdictBanner />}

        <div ref={bottomRef} />
      </div>
    </section>
  );
}
