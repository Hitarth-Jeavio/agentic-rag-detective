"""
Case configuration for the Nilgiri Taj heist demo.

Detectives:
  - Karan Bose  : Rookie — naive RAG, surface read, gets fooled
  - Aryan Sharma: Detective — skeptical agentic RAG, digs deep, finds the hidden pair
  - Priya Menon : Visioned — agentic RAG + images, closes the case definitively
"""

CASE = {
    "id": "001",
    "title": "The Nilgiri Taj Theft",
    "subtitle": "Mumbai Institute of Fine Arts, Mumbai",
    "date": "March 15, 2025 — 02:17 AM",
    "status": "UNSOLVED",
    "classification": "ART THEFT — HIGH VALUE",
    "incident": "Painting 'The Nilgiri Taj' by Ramkrishna Pradhan (₹14.5 crore) stolen from Gallery D",
    "evidence_files": {
        "text": [
            {"icon": "📋", "label": "Security Access Log",    "file": "security_log.md"},
            {"icon": "👤", "label": "Suspect Profiles (3)",   "file": "suspect_profiles.md"},
            {"icon": "🗣️", "label": "Witness Statements",    "file": "witness_statements.md"},
            {"icon": "🖼️", "label": "Gallery Inventory",     "file": "gallery_inventory.md"},
            {"icon": "🔬", "label": "Forensics Report",       "file": "forensics_report.md"},
        ],
        "visual": [
            {"icon": "🗺️", "label": "Gallery Floor Plan",    "file": "images/gallery_floor_plan.png"},
            {"icon": "📷", "label": "CCTV Capture",           "file": "images/cctv_capture.png"},
            {"icon": "🧥", "label": "Lab Coat Evidence",      "file": "images/conservation_lab_coat_at_room_114.png"},
        ],
    },
    "questions": {
        # Karan Bose — surfaces the prominent Singh narrative
        "rookie": (
            "Who is the primary suspect in the theft of 'The Nilgiri Taj' "
            "from the Mumbai Institute of Fine Arts? What does the evidence say?"
        ),
        # Aryan Sharma — skeptical agent, digs deep, finds the real pair
        "detective": (
            "Case #MCP-CIU-2025-001: 'The Nilgiri Taj' was stolen from MIFA Mumbai "
            "on the night of 15 March 2025. "
            "One suspect dominates the surface read of every document. "
            "Your job: before accepting that, check whether any hardware audit, CCTV review, "
            "or technical addendum buried at the end of the case files changes the picture. "
            "Then look for who was quietly present — someone with the specific physical access route, "
            "the specialist technique required for the theft method, and a connection to a known buyer. "
            "Check for phone records, vehicle traces, and any alibi that collapsed under scrutiny. "
            "Conclude with your two most credible suspects — brief, evidence-backed, no more than 200 words."
        ),
        # Priya Menon — uses visual evidence to deliver the definitive arrest
        "visioned": (
            "Case #MCP-CIU-2025-001 — final arrest decision. "
            "Investigate in this exact order: "
            "FIRST — search for any hardware audit results and post-initial addenda in the case files. "
            "A hardware-level clearance removes a suspect entirely — job-role access is not conspiracy. "
            "SECOND — search for the two suspects with physical access to the specific theft route, "
            "the specialist technique required, and a buyer connection or collapsed alibi. "
            "THIRD — retrieve and examine all three visual exhibits separately: "
            "the gallery floor plan (who controls the route), "
            "the CCTV service gate footage (what does the person's clothing and build tell you "
            "about their occupation — and what vehicle is outside), "
            "the Room 114 lab coat forensic evidence (whose coat, what stain, "
            "which occupation does this item belong to and which does it exclude). "
            "Name the culprit. "
            "Three decisive visual clues. Under 150 words."
        ),
    },
}
