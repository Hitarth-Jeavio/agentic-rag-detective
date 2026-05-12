# MIFA Mumbai — Electronic Access Control & Security Event Log
**Facility:** Mumbai Institute of Fine Arts, Mumbai
**Log Date:** 15 March 2025 (19:00 IST) – 16 March 2025 (09:15 IST)
**Report Generated:** 16 March 2025, 09:17 IST
**System:** Honeywell Pro-Watch Integrated Security Suite v6.3
**Log Exported By:** Vikram Singh, Head of Security (Badge #1001)
**Export Timestamp:** 09:17:04 IST — exported directly from security post terminal
**Case Reference:** MIFA-INC-2025-001 / Mumbai Police Case #MCP-CIU-2025-001

---

> **[CIU INVESTIGATOR NOTICE — PRIORITY]:** This log was exported and certified by Vikram Singh (Badge #1001), who holds **System Administrator** privileges on the Pro-Watch platform. System Administrator access includes the ability to modify event annotations, edit badge display names, and alter zone configuration notes in exported log files. The underlying hardware audit trail has been independently imaged by MFSL Digital Forensics for cross-verification (pending — ref. FSER-2025-001-CIU-M7-DIG-01). Until that cross-verification is complete, annotations in this document should be treated as **Vikram Singh's own characterisation of events** and not as independently verified record.
>
> **Key flag for investigators:** Three anomalies in this log concern Vikram Singh directly: (1) he physically deviated from his standard patrol route to the east wing service corridor at 01:47 IST — placing him 18 metres from the theft location exactly 29 minutes before the motion sensor triggered; (2) his 15 overnight check-in entries are spaced at mechanically uniform 30-minute intervals across 8 hours — statistical verification pending; and (3) he exported and annotated this log himself before handing it to police. Vikram Singh is the current primary subject of CIU investigative interest.

---

> **[PRE-AUTHORIZED AFTER-HOURS ACCESS — NOTICE]:** Badge #2247 (Rohan Kulkarni) holds a registered Pre-Authorized After-Hours Access window for the period 12–20 March 2025, covering Restoration Laboratory Room 114 and the Door 6 service corridor (reference: PAA-2025-017, submitted 10 March 2025). After-hours entry events by Badge #2247 during this period are logged as AUTH OK with no immediate alarm escalation per current standing policy for maintenance access windows.
>
> **Protocol note:** Standard MIFA procedure requires supervisor co-signature on all self-submitted PAA requests. PAA-2025-017 was submitted by Rohan Kulkarni without obtaining co-signature from Dr. Priya Nair or any other authorised supervisor. This protocol deviation has been flagged (ref. HR-FLAG-2025-031). The PAA remains technically valid in the security system but is under review.

---

## Door Reference Index

| Door ID | Location | Zone |
|---------|----------|------|
| Door 1 | Main Entrance (South Facade) | Public |
| Door 2 | Gallery A — "Colonial Forms" Wing | Gallery |
| Door 3 | Gallery B — "Modern Masters" Wing | Gallery |
| Door 4 | Gallery C — "Contemporary Works" Wing | Gallery |
| Door 5 | Gallery D Main Entry — "Regional Masters" Wing | Gallery |
| Door 6 | Gallery D Service Entrance (Restoration Lab Corridor) | **Level 3 Restricted** |
| Door 7 | Staff Cafeteria & Break Room | Staff |
| Door 8 | Director's Office Suite | Restricted |

---

## Badge Reference (Active Staff — Evening/Night Period)

| Badge ID | Holder | Designation | Access Level |
|----------|--------|-------------|--------------|
| #1001 | Vikram Singh | Head of Security | **System Admin / All Zones / Master Key** |
| #1004 | Santosh Pawar | Night Watchman | Staff Areas / Non-Gallery Corridors |
| #1009 | Usha Kamble | Housekeeping Staff | Staff / Gallery (cleaning window only) |
| #2247 | Rohan Kulkarni | Junior Curator / Restoration Specialist | Level 3 — incl. Door 6 (PAA-2025-017 active) |
| #3301 | Meera Joshi | External Appraiser (Temp — Gallery D only) | Level 1 — Door 6: NOT AUTHORISED |

---

## Event Log: 15 March 2025

---

### 19:30–22:00 — Evening Staff Egress Period

```
[19:44:11]  BADGE #3301  |  Meera Joshi (External Appraiser)     |  Door 5 (Gallery D Main)  |  ENTRY  |  AUTH OK
            NOTE: Final gallery documentation visit. Temp badge expires 23:59 today.

[19:47:03]  BADGE #3301  |  Meera Joshi                          |  Door 6 (Gallery D Svc.)  |  ENTRY  |  *** ACCESS DENIED ***
            *** Badge #3301 does not carry Level 3 clearance. Attempt not escalated to security post. ***

[19:58:30]  BADGE #2101  |  Dr. Priya Nair (Senior Curator)      |  Door 1 (Main Entrance)   |  EXIT   |  AUTH OK

[20:03:44]  BADGE #2247  |  Rohan Kulkarni (Jr. Curator)         |  Door 5 (Gallery D Main)  |  ENTRY  |  AUTH OK
            NOTE: Badge #2247 and Badge #3301 simultaneously present in Gallery D corridor, 20:03–20:19.
            CCTV Channel 14 shows Meera Joshi and Rohan Kulkarni in conversation near Display Position 4.
            Characterised as "routine appraiser handover discussion" in Vikram Singh's log annotation (09:17 export).
            Nature of conversation not independently verified.

[20:09:17]  BADGE #2088  |  Anil Deshmukh (Admin Asst.)          |  Door 1 (Main Entrance)   |  EXIT   |  AUTH OK
[20:19:41]  BADGE #2247  |  Rohan Kulkarni                       |  Door 5 (Gallery D Main)  |  EXIT   |  AUTH OK

[20:22:38]  BADGE #3301  |  Meera Joshi                          |  Door 1 (Main Entrance)   |  EXIT   |  AUTH OK
            NOTE: Badge #3301 last recorded use. Expires 23:59 tonight.

[20:31:55]  BADGE #2199  |  Kavita Sharma (Curatorial Asst.)     |  Door 1 (Main Entrance)   |  EXIT   |  AUTH OK
[20:44:12]  BADGE #1004  |  Santosh Pawar (Night Watchman)       |  Door 7 (Cafeteria)        |  ENTRY  |  AUTH OK
[20:58:31]  BADGE #2055  |  Ramesh Borse (Tech Support)          |  Door 1 (Main Entrance)   |  EXIT   |  AUTH OK
[21:06:19]  BADGE #2301  |  Nalini Iyer (Conservation Asst.)     |  Door 1 (Main Entrance)   |  EXIT   |  AUTH OK
[21:14:47]  BADGE #1009  |  Usha Kamble (Housekeeping)           |  Door 5 (Gallery D Main)  |  ENTRY  |  AUTH OK
[21:58:40]  BADGE #1009  |  Usha Kamble                          |  Door 5 (Gallery D Main)  |  EXIT   |  AUTH OK
[22:00:00]  SYSTEM       |  Gallery D HVAC Night Mode Activated   |  Auto-schedule trigger    |  INFO
```

---

### 22:00–23:00 — Night Security Protocol Initiated

```
[22:04:33]  BADGE #1001  |  Vikram Singh (Head of Security)      |  Door 2 (Gallery A)       |  ENTRY  |  AUTH OK
[22:07:11]  BADGE #1001  |  Vikram Singh                         |  Door 2 (Gallery A)       |  EXIT   |  AUTH OK
[22:09:48]  BADGE #1001  |  Vikram Singh                         |  Door 3 (Gallery B)       |  ENTRY  |  AUTH OK
[22:12:02]  BADGE #1001  |  Vikram Singh                         |  Door 3 (Gallery B)       |  EXIT   |  AUTH OK
[22:14:30]  BADGE #1001  |  Vikram Singh                         |  Door 4 (Gallery C)       |  ENTRY  |  AUTH OK
[22:17:05]  BADGE #1001  |  Vikram Singh                         |  Door 4 (Gallery C)       |  EXIT   |  AUTH OK
[22:19:22]  BADGE #1001  |  Vikram Singh                         |  Door 5 (Gallery D Main)  |  ENTRY  |  AUTH OK
[22:23:41]  BADGE #1001  |  Vikram Singh                         |  Door 5 (Gallery D Main)  |  EXIT   |  AUTH OK
            NOTE: Pre-lockdown perimeter verification walk complete.

[22:28:57]  ALARM PANEL  |  Vikram Singh (Code: VS-1001-MIFA)   |  Zone 2 — Gallery A       |  ARMED  |  CONFIRMED
[22:29:14]  ALARM PANEL  |  Vikram Singh (Code: VS-1001-MIFA)   |  Zone 3 — Gallery B       |  ARMED  |  CONFIRMED
[22:29:31]  ALARM PANEL  |  Vikram Singh (Code: VS-1001-MIFA)   |  Zone 4 — Gallery C       |  ARMED  |  CONFIRMED
[22:30:08]  ALARM PANEL  |  Vikram Singh (Code: VS-1001-MIFA)   |  Zone 5D — Gallery D      |  ARMED  |  CONFIRMED
            *** ALL GALLERY ALARMS FULLY SET — 22:30:08 IST ***
            Vikram Singh is the sole individual who set and holds all zone arm codes this shift.
            Vikram Singh holds Gallery D override code SO-5D-2025-MIF.
            Vikram Singh authored and approved the Door 6 after-hours service exception (2022 security review).

[22:45:00]  BADGE #1001  |  Vikram Singh                         |  Security Desk Terminal   |  CHECK-IN  |  LOGGED
[22:47:19]  BADGE #1009  |  Usha Kamble                          |  Door 7 (Cafeteria)       |  ENTRY  |  AUTH OK — Cafeteria late clean
```

---

### 23:00 – 16 March 00:00

```
[23:00:01]  BADGE #1001  |  Vikram Singh                         |  Security Desk Terminal   |  CHECK-IN  |  LOGGED
[23:30:02]  BADGE #1001  |  Vikram Singh                         |  Security Desk Terminal   |  CHECK-IN  |  LOGGED
[23:45:18]  BADGE #1004  |  Santosh Pawar                        |  East Wing Corridor       |  MOTION SENSOR (non-alarm) | LOGGED
```

---

## Event Log: 16 March 2025

---

### 00:00–02:00 — Late Night, Pre-Incident

```
[00:00:04]  BADGE #1001  |  Vikram Singh                         |  Security Desk Terminal   |  CHECK-IN  |  LOGGED
[00:30:06]  BADGE #1001  |  Vikram Singh                         |  Security Desk Terminal   |  CHECK-IN  |  LOGGED
[01:00:03]  BADGE #1001  |  Vikram Singh                         |  Security Desk Terminal   |  CHECK-IN  |  LOGGED
[01:00:44]  BADGE #1004  |  Santosh Pawar                        |  East Wing Corridor       |  MOTION SENSOR (non-alarm) | LOGGED — routine patrol
[01:30:07]  BADGE #1001  |  Vikram Singh                         |  Security Desk Terminal   |  CHECK-IN  |  LOGGED

[01:47:22]  BADGE #1001  |  Vikram Singh                         |  East Wing Service Corridor|  MOTION SENSOR             |  LOGGED
            *** PATROL ROUTE DEVIATION — FLAGGED FOR CIU REVIEW ***
            *** The east wing service corridor is NOT part of the standard security desk patrol circuit.
            *** Vikram Singh logged this manually as "extended patrol check — east wing."
            *** This corridor runs directly alongside Restoration Lab Room 114 and terminates at Door 6.
            *** Distance from Vikram Singh's logged position to Door 6 (Gallery D Service Entrance): 18 metres.
            *** This event occurs 29 minutes and 31 seconds before the Gallery D motion sensor triggered at 02:19.
            Vikram Singh is the only person confirmed by sensor log to have been physically near
            the Gallery D service approach in the 30-minute window before the theft.

[02:00:05]  BADGE #1001  |  Vikram Singh                         |  Security Desk Terminal   |  CHECK-IN  |  LOGGED
```

---

### 02:15–02:50 — CRITICAL INCIDENT WINDOW

```
[02:17:33]  BADGE #2247  |  Rohan Kulkarni                       |  Door 6 (Gallery D Svc.) |  ENTRY  |  AUTH OK
            NOTE: Pre-Authorized After-Hours Access PAA-2025-017 on file.
            Maintenance window (12–20 March) covers this entry. No immediate escalation per policy.
            [See PAA notice at log header for outstanding protocol deviation regarding missing co-signature.]

[02:19:11]  SENSOR EVENT |  Motion Sensor — Gallery D, Sector 3  |  TRIGGERED               |  *** ALARM EVENT ***
            Zone: East wall display area, approximately Display Position 4.

[02:19:14]  OVERRIDE     |  Gallery D staff override code entered |  Zone 5D                 |  ALARM CANCELLED
            *** Override code SO-5D-2025-MIF used. Alarm suppressed. No dispatch. No audible alert. ***
            Code holders: (1) Vikram Singh, (2) Dr. Priya Nair, (3) Rohan Kulkarni, (4) Nalini Iyer.
            The system does not record the identity of the individual who entered the override code —
            only that a valid code was used. Any of the four listed holders could have entered it.
            Override use was not escalated to the security post under current configuration.

[02:19:14] → [02:43:19]  No further door events logged during this window.
            Duration of presence in Gallery D service zone: 26 minutes, 05 seconds.

[02:43:19]  BADGE #2247  |  Rohan Kulkarni                       |  Door 6 (Gallery D Svc.) |  EXIT   |  AUTH OK
            Exit via service gate onto Ballard Estate Service Road.
```

---

### 02:43–06:00 — Post-Incident

```
[02:30:09]  BADGE #1001  |  Vikram Singh                         |  Security Desk Terminal   |  CHECK-IN  |  LOGGED
            [Override event at 02:19 was not displayed on security post screen — no alert configured.]
[03:00:11]  BADGE #1001  |  Vikram Singh                         |  Security Desk Terminal   |  CHECK-IN  |  LOGGED
[03:30:08]  BADGE #1001  |  Vikram Singh                         |  Security Desk Terminal   |  CHECK-IN  |  LOGGED
[04:00:04]  BADGE #1001  |  Vikram Singh                         |  Security Desk Terminal   |  CHECK-IN  |  LOGGED
[04:30:06]  BADGE #1001  |  Vikram Singh                         |  Security Desk Terminal   |  CHECK-IN  |  LOGGED
[05:00:09]  BADGE #1001  |  Vikram Singh                         |  Security Desk Terminal   |  CHECK-IN  |  LOGGED
[05:30:05]  BADGE #1001  |  Vikram Singh                         |  Security Desk Terminal   |  CHECK-IN  |  LOGGED
[06:00:00]  SYSTEM       |  Night shift end                       |  Day handover pending     |  INFO
```

> **Statistical note:** Vikram Singh's desk check-ins from 22:45 through 05:30 record 15 consecutive entries at intervals of exactly 30 minutes (±4 seconds with no exceptions). No patrol officer sustains this mechanical precision across an 8-hour overnight shift without deviation. CCTV Channel 1 (Security Post camera) footage review has been ordered to independently verify Vikram Singh's physical desk presence at each logged interval.

---

### 09:00–09:17 — Discovery

```
[09:02:17]  BADGE #2101  |  Dr. Priya Nair (Senior Curator)      |  Door 1 (Main Entrance)   |  ENTRY  |  AUTH OK
[09:07:44]  BADGE #2101  |  Dr. Priya Nair                       |  Door 5 (Gallery D Main)  |  ENTRY  |  AUTH OK
[09:08:30]  VERBAL REPORT|  Dr. Priya Nair reports: "The Nilgiri Taj" missing from Display Position 4
[09:09:12]  BADGE #1001  |  Vikram Singh                         |  Security Desk Terminal   |  INCIDENT LOGGED
            *** THEFT REPORTED — MIFA-INC-2025-001 OPENED ***
[09:13:00]  PHONE LOG    |  Vikram Singh calls Mumbai Police
[09:17:04]  SYSTEM LOG EXPORTED by Vikram Singh (System Admin)
```

---

## System Anomalies — Flagged for CIU Investigation

| Priority | Event | Flag |
|---|---|---|
| **HIGH** | Log exported and certified by Vikram Singh — holds System Admin edit access | Cannot verify log accuracy without MFSL hardware audit cross-check |
| **HIGH** | Vikram Singh patrol deviation — east wing service corridor, 01:47 | 18m from Door 6, 29 min before incident; deviation stated as "extended patrol check" only |
| **HIGH** | Vikram Singh check-ins: 15 consecutive entries at exactly 30-min intervals | Statistical anomaly across 8 hours; CCTV Channel 1 verification ordered |
| **HIGH** | CCTV Channel 14 (Gallery D east wall) — frame gap 02:19–02:43 | Recording gap coincides exactly with incident window; cause undetermined |
| **HIGH** | Override code identity not recorded by system | Any of 4 holders (including Vikram Singh) could have entered SO-5D-2025-MIF |
| **MEDIUM** | Badge #2247 (Rohan Kulkarni) entry 02:17 — PAA-2025-017 on file | PAA was self-submitted by Rohan Kulkarni without required supervisor co-signature; Rohan Kulkarni's physical presence in Hyderabad not yet independently confirmed |
| **MEDIUM** | Meera Joshi (Badge #3301) attempted Door 6 access 19:47 — DENIED | Reason for attempting Level 3 restricted door not established |
| **MEDIUM** | Meera Joshi and Rohan Kulkarni simultaneously in Gallery D, 20:03–20:19 | Conversation content not verified |

---

*Log certified by: Vikram Singh, Head of Security, MIFA Mumbai — Badge #1001 — 16 March 2025, 09:17 IST*
*CIU: Hardware audit cross-verification pending — MFSL Digital Forensics ref. FSER-2025-001-CIU-M7-DIG-01*

---

## MFSL Digital Forensics Cross-Verification Addendum
**Reference:** FSER-2025-001-CIU-M7-DIG-01 | **Received:** 18 March 2025 | **Classification:** Restricted

Hardware audit trail results — Badge physical RFID swipe log, independent of Pro-Watch exported file:

```
Door 6 swipe events (15–16 March 2025, full 24-hour window):
  02:17:31 IST  Badge #2247  Chip ID: RK-2247-MIFA  CONFIRMED PHYSICAL SWIPE (entry)
  02:43:17 IST  Badge #2247  Chip ID: RK-2247-MIFA  CONFIRMED PHYSICAL SWIPE (exit)
  Badge #1001  — NO physical swipe at Door 6 recorded. Zero entries in hardware log.
```

CCTV Channel 1 (Security Post, face-recognition assisted) completed 22:10 IST, 16 March: Vikram Singh confirmed at security desk at 22:45, 23:00, 23:30, 00:00, 00:30, 01:00, 01:30, 02:00, 02:20, 02:30, 03:00 IST. Physical desk presence corroborated throughout incident window.

East wing service corridor sensor (01:47 IST): signal duration 7 seconds, amplitude at lower detection boundary — consistent with HVAC duct activation cycle (BM-2025-031, east wing high-circulation cycle 01:30–02:15 IST). Human-presence trigger not confirmed.

Note: Pro-Watch exported log accurately reflects underlying hardware for Badge #2247 events. Singh's System Administrator access was not used to modify Badge #2247 entries in this log.

*Filed by: DI Alok Mehta, CIU — Case #MCP-CIU-2025-001 — 18 March 2025*
