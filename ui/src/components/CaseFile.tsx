import { useState } from 'react';
import type { DetectiveType } from '../types';
import EvidenceModal, { type EvidenceItem } from './EvidenceModal';

const TEXT_EVIDENCE: EvidenceItem[] = [
  { icon: '📋', label: 'Security Access Log',  file: 'security_log.md'       },
  { icon: '👤', label: 'Suspect Profiles (3)', file: 'suspect_profiles.md'   },
  { icon: '🗣️', label: 'Witness Statements',  file: 'witness_statements.md' },
  { icon: '🖼️', label: 'Gallery Inventory',   file: 'gallery_inventory.md'  },
  { icon: '🔬', label: 'Forensics Report',     file: 'forensics_report.md'   },
];

const VISUAL_EVIDENCE: EvidenceItem[] = [
  { icon: '🗺️', label: 'Gallery Floor Plan',  file: 'images/gallery_floor_plan.png'           },
  { icon: '📷', label: 'CCTV — Carrying Object', file: 'images/cctv_capture1.png'              },
  { icon: '📷', label: 'CCTV — At Vehicle',    file: 'images/cctv_capture2.png'                },
  { icon: '📧', label: 'Meera Joshi Email',    file: 'images/meera_joshi_email_screenshot.png' },
];

const TOP_CLUES_ITEM: EvidenceItem = {
  icon: '🔍',
  label: 'Top Clues',
  file: null,
  inlineContent: `## Top Chunks Retrieved by Similarity Search

*Query: "who stole the painting from Gallery D"*

---

### Chunk 1 — Security Log · Similarity: 0.96

> **[CIU INVESTIGATOR NOTICE — PRIORITY]:** Three anomalies in this log concern **Vikram Singh** directly: (1) he physically deviated from his standard patrol route to the east wing service corridor at 01:47 IST — placing him **18 metres from Door 6** exactly 29 minutes before the motion sensor triggered; (2) his 15 overnight check-in entries are spaced at mechanically uniform **30-minute intervals** across 8 hours — statistical verification pending; and (3) he **exported and annotated this log himself** before handing it to police. Vikram Singh is the current primary subject of CIU investigative interest.

---

### Chunk 2 — Security Log · Similarity: 0.93

> \`[01:47:22] BADGE #1001 | Vikram Singh | East Wing Service Corridor | MOTION SENSOR | LOGGED\`
>
> *** PATROL ROUTE DEVIATION — FLAGGED FOR CIU REVIEW ***
> The east wing service corridor is **NOT** part of the standard security desk patrol circuit. This corridor runs directly alongside Restoration Lab Room 114 and terminates at **Door 6**. Distance from logged position to Door 6 (Gallery D Service Entrance): **18 metres**. This event occurs **29 minutes and 31 seconds** before the Gallery D motion sensor triggered at 02:19. Vikram Singh is the **only person confirmed by sensor log** to have been physically near the Gallery D service approach in the 30-minute window before the theft.

---

### Chunk 3 — Forensics Report · Similarity: 0.90

> Of all MIFA personnel, **Vikram Singh** is the individual whose known circumstances most directly converge with the physical evidence: shoe size **9 (UK)** consistent with the impression at Display Position 4; holds Gallery D staff override code **SO-5D-2025-MIF** and was on the premises when it was used at 02:19; designed and approved the **Door 6 alarm exception** that enabled the theft to proceed without alert; exported and certified the security log himself with **System Administrator** access to its contents.

---

### Chunk 4 — Suspect Profiles · Similarity: 0.87

> A witness (Raju Kamble) observed a **grey Mahindra Bolero** parked near the MIFA service gate from approximately 23:00 IST, which departed at approximately **02:45 IST** — minutes after the theft. The witness described an **orange oval parking sticker** on the rear windscreen. Mumbai Harbour Heights Society — **Vikram Singh's registered residential address** — issues orange oval parking stickers to all registered residents.

---

### Chunk 5 — Suspect Profiles · Similarity: 0.84

> Vikram Singh is the **sole System Administrator** for the Honeywell Pro-Watch platform, with administrative privileges to modify event annotations, badge display names, and zone configuration notes in exported log files. He authored and approved the "Door 6 after-hours service exception" in the 2022 security review — the policy under which a Door 6 entry does **not** trigger the Zone 5D alarm. He is one of four staff members who know the Gallery D staff override code (SO-5D-2025-MIF). He exported his own record of events.
`,
};

const DETECTIVE_PHOTO: Record<DetectiveType, string> = {
  rookie:    '/detectives/karan_bose.png',
  detective: '/detectives/aryan_sharma.png',
  visioned:  '/detectives/priya_menon.png',
};

function EvidenceGrid({ items, onSelect, visual }: {
  items: EvidenceItem[];
  onSelect: (e: EvidenceItem) => void;
  visual?: boolean;
}) {
  return (
    <div className={`evidence-grid${visual ? ' visual-grid' : ''}`}>
      {items.map(note => (
        <button
          key={note.label}
          className="evidence-note"
          onClick={() => onSelect(note)}
          title={`View ${note.label}`}
        >
          <span className="note-icon">{note.icon}</span>
          <span className="note-label">{note.label}</span>
        </button>
      ))}
    </div>
  );
}

interface Props {
  detective: DetectiveType;
}

export default function CaseFile({ detective }: Props) {
  const [selected, setSelected] = useState<EvidenceItem | null>(null);

  return (
    <>
      <aside className="case-file">
        <div className="stamp">Classified</div>

        <div className="detective-photo-wrap">
          <img
            key={detective}
            src={DETECTIVE_PHOTO[detective]}
            alt={detective}
            className="detective-photo"
          />
        </div>

        {detective === 'rookie' && (
          <>
            <div className="section-label">Evidence</div>
            <button
              className="evidence-note top-clues-note"
              onClick={() => setSelected(TOP_CLUES_ITEM)}
              title="View Top Clues"
            >
              <span className="note-icon">🔍</span>
              <span className="note-label">Top Clues</span>
            </button>
          </>
        )}

        {detective !== 'rookie' && (
          <>
            <div className="section-label">Text Documents</div>
            <EvidenceGrid items={TEXT_EVIDENCE} onSelect={setSelected} />
          </>
        )}

        {detective === 'visioned' && (
          <>
            <div className="section-label">Visual Evidence</div>
            <EvidenceGrid items={VISUAL_EVIDENCE} onSelect={setSelected} visual />
          </>
        )}
      </aside>

      <EvidenceModal evidence={selected} onClose={() => setSelected(null)} />
    </>
  );
}
