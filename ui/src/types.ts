export type LogEntryType =
  | 'thinking'
  | 'searching'
  | 'evidence'
  | 'grading'
  | 'requery'
  | 'visual'
  | 'verdict'
  | 'error';

export interface LogEntry {
  id: number;
  type: LogEntryType;
  content: string;
}

export type InvestigationStatus = 'idle' | 'running' | 'done' | 'error';

export interface InvestigationState {
  status: InvestigationStatus;
  entries: LogEntry[];
}

export type DetectiveType = 'rookie' | 'detective' | 'visioned';
