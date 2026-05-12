import { useEffect, useState } from 'react';
import ReactMarkdown from 'react-markdown';
import remarkGfm from 'remark-gfm';

export interface EvidenceItem {
  icon: string;
  label: string;
  file: string | null;
  inlineContent?: string;
}

interface Props {
  evidence: EvidenceItem | null;
  onClose: () => void;
}

export default function EvidenceModal({ evidence, onClose }: Props) {
  const [content, setContent] = useState<string | null>(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    if (!evidence) return;
    setContent(null);
    setError(null);

    if (evidence.inlineContent) {
      setContent(evidence.inlineContent);
      return;
    }

    if (!evidence.file) {
      setError('Evidence file not yet available.');
      return;
    }

    if (evidence.file.match(/\.(png|jpg|jpeg|gif)$/i)) return; // images don't need fetch

    setLoading(true);
    fetch(`/api/evidence/${evidence.file}`)
      .then(r => {
        if (!r.ok) throw new Error(`HTTP ${r.status}`);
        return r.text();
      })
      .then(text => { setContent(text); setLoading(false); })
      .catch(e => { setError(String(e)); setLoading(false); });
  }, [evidence]);

  // close on Escape
  useEffect(() => {
    const handler = (e: KeyboardEvent) => { if (e.key === 'Escape') onClose(); };
    window.addEventListener('keydown', handler);
    return () => window.removeEventListener('keydown', handler);
  }, [onClose]);

  if (!evidence) return null;

  const isImage = evidence.file?.match(/\.(png|jpg|jpeg|gif)$/i);

  return (
    <div className="modal-overlay" onClick={onClose}>
      <div className="modal-box" onClick={e => e.stopPropagation()}>
        <div className="modal-header">
          <span className="modal-icon">{evidence.icon}</span>
          <span className="modal-title">{evidence.label}</span>
          <button className="modal-close" onClick={onClose}>✕</button>
        </div>
        <div className="modal-body">
          {loading && <div className="modal-loading">Loading evidence…</div>}
          {error   && <div className="modal-error">{error}</div>}
          {isImage && evidence.file && (
            <img
              className="modal-image"
              src={`/api/evidence/${evidence.file}`}
              alt={evidence.label}
            />
          )}
          {content && (
            <div className="modal-markdown">
              <ReactMarkdown remarkPlugins={[remarkGfm]}>{content}</ReactMarkdown>
            </div>
          )}
        </div>
      </div>
    </div>
  );
}
