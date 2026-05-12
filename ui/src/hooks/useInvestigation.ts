import { useState, useRef, useCallback, useEffect } from 'react';
import type { DetectiveType, InvestigationState, LogEntry, LogEntryType } from '../types';

export function useInvestigation(type: DetectiveType) {
  const [state, setState] = useState<InvestigationState>({
    status: 'idle',
    entries: [],
  });

  const esRef = useRef<EventSource | null>(null);
  const counterRef = useRef(0);

  const closeES = useCallback(() => {
    if (esRef.current) {
      esRef.current.close();
      esRef.current = null;
    }
  }, []);

  const start = useCallback(() => {
    closeES();
    counterRef.current = 0;

    setState({ status: 'running', entries: [] });

    const es = new EventSource(`/api/${type}/stream`);
    esRef.current = es;

    es.onmessage = (event: MessageEvent) => {
      try {
        const parsed = JSON.parse(event.data as string) as { type: string; content: string };

        if (parsed.type === 'done') {
          setState(prev => ({ ...prev, status: 'done' }));
          closeES();
          return;
        }

        if (parsed.type === 'error') {
          const entry: LogEntry = {
            id: ++counterRef.current,
            type: 'error',
            content: parsed.content,
          };
          setState(prev => ({ ...prev, status: 'error', entries: [...prev.entries, entry] }));
          closeES();
          return;
        }

        const entry: LogEntry = {
          id: ++counterRef.current,
          type: parsed.type as LogEntryType,
          content: parsed.content,
        };
        setState(prev => ({ ...prev, entries: [...prev.entries, entry] }));
      } catch {
        // malformed event — skip
      }
    };

    es.onerror = () => {
      setState(prev => ({ ...prev, status: 'error' }));
      closeES();
    };
  }, [type, closeES]);

  const reset = useCallback(() => {
    closeES();
    counterRef.current = 0;
    setState({ status: 'idle', entries: [] });
  }, [closeES]);

  // cleanup on unmount
  useEffect(() => {
    return () => {
      closeES();
    };
  }, [closeES]);

  return { state, start, reset };
}
