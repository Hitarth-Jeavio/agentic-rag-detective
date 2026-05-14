# Demo Guide — The Bharatmata Theft Investigation

## Setup (run once before the session)

```bash
cd /home/hitarthpatel/docs/presentation/demo

# 1. Install Python dependencies
pip install -r requirements.txt
pip install fastapi uvicorn python-dotenv

# 2. Install frontend dependencies
cd ui && npm install && cd ..

# 3. Set OpenAI key
export OPENAI_API_KEY=your_key_here

# 4. Ensure images are in:
#    knowledge_base/heist/images/
#      - gallery_floor_plan.png
#      - cctv_capture1.png          (service gate — person carrying painting, 02:43:19)
#      - cctv_capture2.png          (service gate — person loading vehicle, 02:43:28)
#      - meera_joshi_email_screenshot.png

# 5. Ingest the heist case documents (only needed once, or after uploading images)
python knowledge_base/ingest_heist.py
```

## Running the Demo (2 terminals)

```bash
# Terminal 1 — Backend API
cd /home/hitarthpatel/docs/presentation/demo
uvicorn api.main:app --reload --port 8000

# Terminal 2 — Frontend
cd /home/hitarthpatel/docs/presentation/demo/ui
npm run dev
```

Open **http://localhost:5173** in the browser. Use full screen.

---

## Demo Flow (live presentation)

### Before you open the browser

*"We just saw why classic RAG fails. Now let's watch three different detectives investigate the same case — live."*

Open the browser to http://localhost:5173. The board should show with the case file on the left.

---

### Tab 1 — The Rookie

Click **THE ROOKIE** tab. Click **START INVESTIGATION**.

**While it runs (fast — 3–4 seconds):**
*"One query. Grabs the first document that mentions a suspect. Picks the most obvious name."*

**After verdict:**
*"Confident. Wrong. Vikram Singh is the head of security — but the security log proves he was at his post all night. The Rookie never checked."*

---

### Tab 2 — The Detective

Click **THE DETECTIVE** tab. Click **START INVESTIGATION**.

**While searching events appear (orange):**
*"Watch it decompose — it's not asking one question. It's asking: who had access that night, whose alibi doesn't hold, who matches the physical evidence."*

**While grading events appear (teal):**
*"It's grading its own evidence. Asking itself — does this actually answer the sub-question?"*

**When requery appears:**
*"Score was too low. Re-opened the search with a better query. That's self-correction."*

**After verdict:**
*"Badge #2247. Door 6. 2:17 AM. Rohan Kulkarni — claimed to be in Delhi. Conference records say no-show. The Detective crossed three sources to get there."*

---

### Tab 3 — Detective + Vision

Click **DETECTIVE + VISION** tab. Click **START INVESTIGATION**.

**When visual events appear (red):**
*"Now it's pulling the charts and floor plan. Let it read."*

**After the visual analysis section:**
*"The timeline chart placed Badge #2247 at the exact moment. The floor plan showed the only camera-blind route from Door 6 to Gallery D. That's information no text document contained — it was only in the images."*

**After verdict:**
*"Case closed. Same case, three investigators. The Rookie guessed. The Detective reasoned. The Visioned Detective read every piece of evidence — including what the camera saw."*

---

## Fallback if the API is down

Refresh the page. If still broken, explain the flow verbally:

*"The Rookie's first vector hit was the suspect profiles document — it grabbed the most prominent name. The trained detective decomposed the question into three sub-queries, graded each one, and cross-referenced the security log. The badge entry at 2:17 AM for Badge #2247 was the key fact — only surfaced by targeted retrieval."*

---

## Pre-Session Checklist

- [ ] `OPENAI_API_KEY` exported in shell
- [ ] `python knowledge_base/ingest_heist.py` completed successfully (shows count > 0)
- [ ] Backend running: `uvicorn api.main:app --port 8000` — check http://localhost:8000/api/status
- [ ] Frontend running: `npm run dev` — check http://localhost:5173
- [ ] Browser in full screen, zoomed to 110%
- [ ] All 4 images present in `knowledge_base/heist/images/`
- [ ] Run all 3 tabs once as a dry run before the session
- [ ] Close Slack, notifications, email
