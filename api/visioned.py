"""
Detective Priya Menon: LangGraph ReAct agent with text + image tools.
Skeptical like Aryan Sharma but has access to visual evidence that closes the case.
"""
import os
import sys
from typing import Generator

from fastapi import APIRouter
from fastapi.responses import StreamingResponse
from langchain_core.messages import HumanMessage
from langchain_openai import ChatOpenAI
from langchain.agents import create_agent

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from agent.tools import (
    analyze_image_evidence,
    grade_relevance,
    retrieve_documents,
    retrieve_image_context,
    set_collection as _set_tools_collection,
)

from .cases import CASE
from .streaming import map_langgraph_chunk, sse, _text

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

Step 3 — For EACH of the four visual exhibits: call retrieve_image_context to get the path, \
then IMMEDIATELY call analyze_image_evidence with that path to actually examine the image. \
Never reason about what an image shows without calling analyze_image_evidence first. \
Do all four in sequence:
  (a) retrieve_image_context("gallery floor plan service corridor Door 6 access route") \
      → analyze_image_evidence: "Which room is adjacent to Door 6? Who holds that key?"
  (b) retrieve_image_context("CCTV service gate person carrying painting dark clothing 02:43:19") \
      → analyze_image_evidence: "What clothing and build does the person have? What occupation does this match?"
  (c) retrieve_image_context("CCTV service gate person loading vehicle van registration 02:43:28") \
      → analyze_image_evidence: "Read the vehicle registration plate character by character. \
         Then compare it exactly to Meera Joshi's registered plate MH-02-BK-4872. \
         Do they match? If not, state clearly what the plate IS and what this means for Meera Joshi."
  (d) retrieve_image_context("Meera Joshi email documentation request insurance valuation Antwerp") \
      → analyze_image_evidence: "Who sent and received this email? What documentation is requested? \
         What does this prove about the Antwerp buyer connection?"

Step 4: Draw your arrest from what you actually observed in the images — not from the text narrative. \
A plate that does NOT match a suspect's registered vehicle CLEARS that suspect on vehicle evidence.

BEFORE EACH TOOL CALL: One sentence on what you are looking for. Then call the tool.

VERDICT FORMAT — use exactly this layout:
🔴 ARRESTED: [Full Name] — [one sentence: the decisive evidence]
✅ CLEARED: [Full Name] — [one short reason]
✅ CLEARED: [Full Name] — [one short reason]
Then four bullet points — one decisive visual clue per bullet. Under 200 words total. \
End your verdict with this exact line: \
In conclusion: [Arrested Name] is responsible because [one decisive visual reason]."""


def set_collection(col) -> None:
    global _agent
    _set_tools_collection(col)
    llm = ChatOpenAI(model="gpt-5.4-mini", streaming=True)
    _agent = create_agent(
        llm,
        tools=[retrieve_documents, grade_relevance, retrieve_image_context, analyze_image_evidence],
        system_prompt=VISIONED_PROMPT,
    )



def _stream_visioned() -> Generator:
    question = CASE["questions"]["visioned"]

    print("\n" + "="*60)
    print("🔍 DETECTIVE PRIYA MENON — STARTING INVESTIGATION (WITH VISION)")
    print("="*60)
    print(f"Question: {question[:120]}...")
    print("="*60 + "\n")

    step = 0

    for chunk in _agent.stream(
        {"messages": [HumanMessage(content=question)]},
        stream_mode="updates",
    ):
        if "model" in chunk:
            for msg in chunk["model"].get("messages", []):
                if hasattr(msg, "tool_calls") and msg.tool_calls:
                    reasoning = _text(getattr(msg, "content", "")).strip()
                    if reasoning:
                        print(f"\n💭 REASONING: {reasoning[:300]}")
                    for tc in msg.tool_calls:
                        step += 1
                        tool_name = tc.get("name", "")
                        query = tc.get("args", {}).get("query") or tc.get("args", {}).get("question") or ""
                        if tool_name == "retrieve_image_context":
                            print(f"  → [{step}] 🖼️  {tool_name}({query[:80]})")
                        elif tool_name == "analyze_image_evidence":
                            img = tc.get("args", {}).get("image_path", "")
                            q = tc.get("args", {}).get("question", "")
                            print(f"  → [{step}] 🔬 {tool_name}({img[-40:]} | {q[:60]})")
                        else:
                            print(f"  → [{step}] {tool_name}({query[:80]})")
                else:
                    verdict = _text(getattr(msg, "content", "")).strip()
                    if verdict:
                        print(f"\n📋 VERDICT:\n{verdict[:500]}\n")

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
