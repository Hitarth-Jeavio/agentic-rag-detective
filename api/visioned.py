"""
Detective Priya Menon: LangGraph ReAct agent with text + image tools.
Skeptical like Aryan Sharma but has access to visual evidence that closes the case.
"""
import os
import sys
from typing import Generator

from fastapi import APIRouter
from fastapi.responses import StreamingResponse
from langchain_core.messages import HumanMessage, ToolMessage
from langchain_openai import ChatOpenAI
from langgraph.prebuilt import create_react_agent

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from agent.multimodal import reason_over_image_and_text
from agent.tools import (
    grade_relevance,
    retrieve_documents,
    retrieve_image_context,
    set_collection as _set_tools_collection,
)

from .cases import CASE
from .streaming import map_langgraph_chunk, sse

router = APIRouter()
_agent = None

VISIONED_PROMPT = """You are Detective Priya Menon, Mumbai Art Crimes Unit — senior investigator, art crime specialisation. \
You have text evidence AND visual evidence. The visual evidence is what closes this case.

YOUR METHOD — follow in strict order:

Step 1 — Verify the prominent suspect FIRST: \
The most prominent name in the case files may already have been cleared. \
Search specifically for hardware audit results and post-initial-investigation addenda \
(look at the END of documents and in restricted footnotes). \
A suspect cleared by hardware-level forensic evidence is REMOVED from consideration entirely — \
their job-role access alone is not conspiracy evidence.

Step 2 — Find the quiet suspects: \
Search for who had the specific physical access route, specialist technical knowledge, \
and an undisclosed buyer connection or failed alibi. These appear in secondary evidence.

Step 3 — Retrieve ALL THREE visual exhibits with separate searches: \
  - "gallery floor plan service corridor Door 6 access route key holder" \
  - "CCTV service gate person carrying object gloves clothing vehicle" \
  - "lab coat Room 114 forensic cuff stain embroidered initials" \
For each image: what does it prove, and who does it eliminate based on their occupation, \
build, or access?

Step 4: One suspect is cleared by what they ARE — their occupation, their clothing, their tools. \
One suspect is confirmed by the same logic. That is your arrest.

BEFORE EACH TOOL CALL: One or two sentences on what you are looking for. Then call the tool.

VERDICT: Culprit. \
Three bullet points — one decisive clue per bullet. Under 150 words."""


def set_collection(col) -> None:
    global _agent
    _set_tools_collection(col)
    llm = ChatOpenAI(model="gpt-5.4-mini", streaming=True)
    _agent = create_react_agent(
        model=llm,
        tools=[retrieve_documents, grade_relevance, retrieve_image_context],
        prompt=VISIONED_PROMPT,
    )


def _extract_image_path(tool_content: str) -> str | None:
    for line in tool_content.split("\n"):
        if line.startswith("IMAGE_PATH:"):
            path = line.replace("IMAGE_PATH:", "").strip()
            return path if path else None
    return None


def _stream_visioned() -> Generator:
    question = CASE["questions"]["visioned"]

    print("\n" + "="*60)
    print("🔍 DETECTIVE PRIYA MENON — STARTING INVESTIGATION (WITH VISION)")
    print("="*60)
    print(f"Question: {question[:120]}...")
    print("="*60 + "\n")

    all_tool_messages: list[ToolMessage] = []
    final_text_answer: str = ""
    step = 0

    for chunk in _agent.stream(
        {"messages": [HumanMessage(content=question)]},
        stream_mode="updates",
    ):
        if "tools" in chunk:
            for msg in chunk["tools"].get("messages", []):
                if isinstance(msg, ToolMessage):
                    all_tool_messages.append(msg)

        if "agent" in chunk:
            for msg in chunk["agent"].get("messages", []):
                if hasattr(msg, "tool_calls") and msg.tool_calls:
                    if hasattr(msg, "content") and msg.content and isinstance(msg.content, str):
                        print(f"\n💭 REASONING: {msg.content.strip()[:300]}")
                    for tc in msg.tool_calls:
                        step += 1
                        tool_name = tc.get("name", "")
                        query = tc.get("args", {}).get("query") or tc.get("args", {}).get("question") or ""
                        if tool_name == "retrieve_image_context":
                            print(f"  → [{step}] 🖼️  {tool_name}({query[:80]})")
                        else:
                            print(f"  → [{step}] {tool_name}({query[:80]})")
                elif hasattr(msg, "content") and isinstance(msg.content, str) and msg.content.strip():
                    if not getattr(msg, "tool_calls", None):
                        final_text_answer = msg.content
                        print(f"\n📋 VERDICT:\n{msg.content[:500]}\n")

        if "tools" in chunk:
            for msg in chunk["tools"].get("messages", []):
                content = str(getattr(msg, "content", ""))
                if content:
                    if "IMAGE_PATH:" in content:
                        print(f"     ↳ 🖼️  Image retrieved: {content[:100].strip()}...")
                    else:
                        print(f"     ↳ Result snippet: {content[:120].strip()}...")

        for event in map_langgraph_chunk(chunk):
            yield event

    # Post-stream cross-modal reasoning — run on ALL retrieved images, not just the first
    seen_paths: set[str] = set()
    for tm in all_tool_messages:
        content = str(tm.content)
        if "IMAGE_PATH:" not in content:
            continue
        # A single tool message can contain multiple IMAGE_PATH entries
        for line in content.split("\n"):
            if not line.startswith("IMAGE_PATH:"):
                continue
            image_path = line.replace("IMAGE_PATH:", "").strip()
            if not image_path or image_path in seen_paths:
                continue
            if not os.path.isfile(image_path):
                continue
            seen_paths.add(image_path)
            image_name = os.path.basename(image_path)
            print(f"\n🖼️  Cross-modal analysis: {image_name}")
            try:
                augmented = reason_over_image_and_text(
                    question=question,
                    image_path=image_path,
                    text_context=final_text_answer,
                )
                print(f"  ↳ {augmented[:300]}...")
                yield sse("visual", f"[{image_name}] {augmented[:600]}")
            except Exception as exc:
                print(f"  ↳ Failed: {exc}")
                yield sse("visual", f"[{image_name}] Visual analysis skipped: {exc}")

    yield sse("done", "")
    print("\n" + "="*60)
    print("✅ DETECTIVE PRIYA MENON — CASE CLOSED")
    print("="*60 + "\n")


@router.get("/visioned/stream")
async def visioned_stream():
    return StreamingResponse(
        _stream_visioned(),
        media_type="text/event-stream",
        headers={
            "Cache-Control": "no-cache",
            "X-Accel-Buffering": "no",
            "Connection": "keep-alive",
        },
    )
