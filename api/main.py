"""
FastAPI application entry point.
Wires the ChromaDB collection into all three detective routers on startup.
"""
import os
import sys

# Load .env from the demo/ root before any OpenAI/LangChain imports
_HERE = os.path.dirname(os.path.abspath(__file__))
try:
    from dotenv import load_dotenv
    load_dotenv(os.path.join(_HERE, "..", ".env"))
except ImportError:
    pass

import mimetypes
from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse, PlainTextResponse

# Ensure the project root (demo/) is on sys.path so `agent.*` imports resolve
sys.path.insert(0, _HERE + "/..")

from agent.vector_store import get_client, get_or_create_collection

from .cases import CASE
from . import detective, rookie, visioned
from .detective import set_collection as detective_set
from .rookie import set_collection as rookie_set
from .visioned import set_collection as visioned_set

app = FastAPI(title="Detective Demo API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://localhost:3000"],
    allow_methods=["GET", "POST"],
    allow_headers=["*"],
)

CHROMA_DIR = os.path.abspath(os.path.join(_HERE, "..", "chroma_db"))
COLLECTION_NAME = "heist_case"


@app.on_event("startup")
def startup() -> None:
    """Load the ChromaDB collection and inject it into all three routers."""
    client = get_client(CHROMA_DIR)
    collection = get_or_create_collection(client, COLLECTION_NAME)

    # All three personas share the same collection.
    # set_collection in agent/tools.py sets a module-level global, so calling
    # it once here is enough — detective_set / visioned_set also call it, but
    # since they all use the same collection there is no conflict.
    rookie_set(collection)
    detective_set(collection)
    visioned_set(collection)

    print(
        f"[startup] Collection '{COLLECTION_NAME}' loaded — "
        f"{collection.count()} document(s) indexed"
    )


# Register routers under /api prefix
app.include_router(rookie.router, prefix="/api")
app.include_router(detective.router, prefix="/api")
app.include_router(visioned.router, prefix="/api")


@app.get("/api/status")
def status() -> dict:
    return {"status": "ok", "case": CASE["title"]}


@app.get("/api/case")
def get_case() -> dict:
    return CASE


EVIDENCE_DIR = Path(_HERE).parent / "knowledge_base" / "heist"


@app.get("/api/evidence/{filename:path}")
def get_evidence(filename: str):
    path = (EVIDENCE_DIR / filename).resolve()
    if not str(path).startswith(str(EVIDENCE_DIR.resolve())):
        raise HTTPException(status_code=403)
    if not path.exists():
        raise HTTPException(status_code=404)
    if path.suffix == ".md":
        return PlainTextResponse(path.read_text(encoding="utf-8"))
    mime = mimetypes.guess_type(str(path))[0] or "application/octet-stream"
    return FileResponse(str(path), media_type=mime)
