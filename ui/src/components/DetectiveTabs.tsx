import type { DetectiveType } from "../types";

interface Tab {
  id: DetectiveType;
  label: string;
}

const TABS: Tab[] = [
  { id: "rookie", label: "Sub-Inspector Karan Bose" },
  { id: "detective", label: "Detective Aryan Sharma" },
  { id: "visioned", label: "Inspector Priya Menon" },
];

interface Props {
  active: DetectiveType;
  onSelect: (t: DetectiveType) => void;
}

export default function DetectiveTabs({ active, onSelect }: Props) {
  return (
    <div className="tabs">
      {TABS.map((t) => (
        <button
          key={t.id}
          className={`tab ${active === t.id ? "active" : ""}`}
          onClick={() => onSelect(t.id)}
        >
          {t.label}
        </button>
      ))}
    </div>
  );
}
