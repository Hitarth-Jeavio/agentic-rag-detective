import { useState } from 'react';
import { useInvestigation } from './hooks/useInvestigation';
import DetectiveTabs from './components/DetectiveTabs';
import CaseFile from './components/CaseFile';
import InvestigationLog from './components/InvestigationLog';
import type { DetectiveType } from './types';

export default function App() {
  const [active, setActive] = useState<DetectiveType>('rookie');

  // Each detective keeps its own state — preserved when switching tabs
  const rookieInv    = useInvestigation('rookie');
  const detectiveInv = useInvestigation('detective');
  const visionedInv  = useInvestigation('visioned');

  const investigations = {
    rookie:    rookieInv,
    detective: detectiveInv,
    visioned:  visionedInv,
  } as const;

  const current = investigations[active];

  return (
    <div className="board">
      <header className="board-header">
        <span className="header-badge">Case #001</span>
        <h1>The Nilgiri Taj Theft</h1>
        <span className="header-location">Mumbai Institute of Fine Arts — Mumbai</span>
      </header>

      <DetectiveTabs active={active} onSelect={setActive} />

      <div className="board-body">
        <CaseFile detective={active} />
        <InvestigationLog
          state={current.state}
          onStart={current.start}
          onReset={current.reset}
          detective={active}
        />
      </div>
    </div>
  );
}
