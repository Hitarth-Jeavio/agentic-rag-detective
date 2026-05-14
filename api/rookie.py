"""
Karan Bose — Rookie Detective: naive single-pass RAG, no tool use, no re-querying.
Top-2 vector results only. Answers from surface context. Gets fooled by the misdirection.
"""
import json
import sys
import os
from typing import Generator

from fastapi import APIRouter
from fastapi.responses import StreamingResponse
from openai import OpenAI

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from agent.gemini_embed import embed_text

from .cases import CASE

router = APIRouter()
_collection = None


def set_collection(col) -> None:
    global _collection
    _collection = col


def _stream_rookie() -> Generator:
    question = CASE["questions"]["rookie"]

    print("\n" + "="*60)
    print("🔍 DETECTIVE KARAN BOSE — STARTING INVESTIGATION (ROOKIE)")
    print("="*60)
    print(f"Question: {question}")
    print("="*60 + "\n")

    yield f"data: {json.dumps({'type': 'searching', 'content': question})}\n\n"

    if _collection.count() == 0:
        yield f"data: {json.dumps({'type': 'error', 'content': 'Knowledge base is empty. Run: python knowledge_base/ingest_heist.py'})}\n\n"
        return

    # Simple vector search — only 2 results, no grading, no re-query
    try:
        results = _collection.query(query_embeddings=[embed_text(question)], n_results=2)
        print(f"  → Retrieved {len(results['documents'][0])} chunks from knowledge base")
    except Exception as e:
        print(f"  → ERROR: {e}")
        yield f"data: {json.dumps({'type': 'error', 'content': str(e)})}\n\n"
        return

    docs = results["documents"][0] if results["documents"] else []
    sources = [m.get("source", "unknown") for m in results["metadatas"][0]] if results.get("metadatas") else []

    if not docs:
        yield f"data: {json.dumps({'type': 'error', 'content': 'No documents found.'})}\n\n"
        return

    for i, (doc, src) in enumerate(zip(docs, sources)):
        print(f"  → Chunk {i+1} from [{src}]: {doc[:100].strip()}...")

    # Show the first retrieved chunk as evidence
    yield f"data: {json.dumps({'type': 'evidence', 'content': docs[0][:400]})}\n\n"

    context = "\n\n".join(docs[:2])

    client = OpenAI()
    full_verdict = ""
    print("\n  → Querying LLM with surface context only...")

    with client.chat.completions.create(
        model="gpt-5.4-mini",
        messages=[
            {
                "role": "system",
                "content": (
                    "You are Detective Karan Bose, a junior investigator. "
                    "Answer the question using only the provided case evidence. "
                    "Be direct and confident. State your conclusion clearly. "
                    "End your response with this exact line: "
                    "In conclusion: [Suspect Name] is responsible because [one key reason]."
                ),
            },
            {
                "role": "user",
                "content": f"Case evidence:\n{context}\n\nQuestion: {question}",
            },
        ],
        stream=True,
    ) as stream:
        for chunk in stream:
            delta = chunk.choices[0].delta.content or ""
            if delta:
                full_verdict += delta

    print(f"\n📋 VERDICT: {full_verdict[:300]}...\n")
    yield f"data: {json.dumps({'type': 'verdict', 'content': full_verdict})}\n\n"
    yield f"data: {json.dumps({'type': 'done', 'content': ''})}\n\n"

    print("="*60)
    print("✅ DETECTIVE KARAN BOSE — DONE")
    print("="*60 + "\n")


@router.get("/rookie/stream")
async def rookie_stream():
    return StreamingResponse(
        _stream_rookie(),
        media_type="text/event-stream",
        headers={
            "Cache-Control": "no-cache",
            "X-Accel-Buffering": "no",
            "Connection": "keep-alive",
        },
    )
