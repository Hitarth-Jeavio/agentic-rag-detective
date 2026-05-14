# Agentic RAG Detective

A live demo that shows the evolution from naive RAG to agentic, multimodal RAG — through three detectives investigating the same art heist.

---

## The Case

*The Nilgiri Taj*, an 1903 oil painting valued at ₹14.5 crore, has been stolen from the Mumbai Institute of Fine Arts. Three detectives are assigned. Same evidence. Same knowledge base. Very different results.

| Detective | Approach | Verdict |
|---|---|---|
| **Sub-inspector Karan Bose** | Single vector query, top-k retrieval | Wrong suspect, high confidence |
| **Detective Aryan Sharma** | Query decomposition, self-grading, re-query | Correct suspect, evidence trail |
| **Detective Priya Menon (Vision)** | Agentic RAG + multimodal image analysis | Correct suspect + visual corroboration |

---

## Architecture

```
Frontend (React + Vite)
        │  SSE stream
        ▼
Backend (FastAPI)
    ├── /api/rookie     — single-shot RAG
    ├── /api/detective  — LangGraph agentic loop
    └── /api/visioned   — agentic + vision (GPT-4o)
        │
        ▼
ChromaDB (local) ◄── knowledge_base/heist/
    ├── forensics_report.md
    ├── suspect_profiles.md
    ├── security_log.md
    ├── witness_statements.md
    ├── gallery_inventory.md
    └── images/
        ├── gallery_floor_plan.png
        ├── cctv_capture1.png
        ├── cctv_capture2.png
        └── meera_joshi_email_screenshot.png
```

---

## Stack

- **Backend:** Python, FastAPI, LangChain, LangGraph, ChromaDB
- **LLM:** OpenAI GPT-4o (text + vision)
- **Embeddings:** OpenAI `text-embedding-3-small`
- **Frontend:** React, TypeScript, Vite
- **Streaming:** Server-Sent Events (SSE)

---

## Setup

### 1. Clone and install

```bash
git clone git@github.com:Hitarth-Jeavio/agentic-rag-detective.git
cd agentic-rag-detective

pip install -r requirements.txt
cd ui && npm install && cd ..
```

### 2. Configure environment

```bash
cp .env.example .env
# Edit .env and set your OPENAI_API_KEY
```

### 3. Ingest the knowledge base

```bash
python knowledge_base/ingest_heist.py
```

This chunks and embeds all case documents (and images) into a local ChromaDB collection.

### 4. Run

**Terminal 1 — Backend**
```bash
uvicorn api.main:app --reload --port 8000
```

**Terminal 2 — Frontend**
```bash
cd ui && npm run dev
```

Open **http://localhost:5173**

---

## Demo Flow

1. **Tab 1 — Sub-inspector Karan Bose (The Rookie):** Watch him fire one query, grab the most prominent name in the docs, and return a confident wrong answer.

2. **Tab 2 — Detective Aryan Sharma:** Watch him decompose the question into sub-queries, grade his own evidence, re-query when scores are too low, and cross-reference three sources before issuing a verdict.

3. **Tab 3 — Detective Priya Menon (Vision):** Same agentic loop, but now she pulls the floor plan and CCTV images. The timeline chart places Badge #2247 at Door 6 at 2:17 AM. The floor plan shows the only camera-blind route. Information that existed nowhere in the text.

---

## Project Structure

```
.
├── api/                   # FastAPI routers (rookie, detective, visioned)
├── agent/                 # LangGraph agent, tools, vector store, multimodal
├── knowledge_base/
│   └── heist/             # Case documents + images
├── ui/                    # React frontend
│   └── src/
│       ├── components/    # DetectiveTabs, InvestigationLog, VerdictBanner, ...
│       └── hooks/         # useInvestigation (SSE hook)
├── requirements.txt
├── .env.example
└── DEMO_GUIDE.md          # Presenter notes
```

---

## Environment Variables

| Variable | Description |
|---|---|
| `OPENAI_API_KEY` | Required. Used for embeddings and GPT-4o inference. |
| `CHROMA_PERSIST_DIR` | Optional. Defaults to `./chroma_db`. |
