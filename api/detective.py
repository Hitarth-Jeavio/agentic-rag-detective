"""
Detective Aryan Sharma: LangGraph ReAct agent — skeptical, deep-reading, never trusts the obvious suspect.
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
    grade_relevance,
    retrieve_documents,
    set_collection as _set_tools_collection,
)

from .cases import CASE
from .streaming import map_langgraph_chunk, sse, _text

router = APIRouter()
_agent = None

DETECTIVE_PROMPT = """You are Detective Aryan Sharma, Mumbai Art Crimes Unit. \
You have built your career on one principle: the most prominent name is almost never the culprit. \
You do not arrest names — you arrest facts.

YOUR METHOD — follow this exactly:

Step 1: Identify the most prominent suspect in the documents. \
Note what makes them prominent — then immediately look for evidence that contradicts it. \
Check technical annexes, restricted addenda, and footnotes at the END of documents. \
Clearances and corrections are always buried there.

Step 2: If the prominent suspect has been weakened by deeper evidence, pivot. \
Look for who else had physical access to the specific route used, specialist technical knowledge, \
and a connection to a buyer or financial motive. \
These suspects appear quietly — dry footnotes, minor log entries, secondary witness accounts.

Step 3: Cross-reference across files. A phone record in one file might explain a vehicle in another. \
A conservation technique in forensics might identify a specific person in the profiles.

Step 4: Build your shortlist. Name the two most credible suspects and what differentiates them.

BEFORE EACH TOOL CALL: State your reasoning in one or two sentences — \
what you are looking for and why the previous evidence led you here. Then call the tool.

VERDICT FORMAT: Brief. Confident. Name your prime suspect(s). \
Two or three bullet points of key evidence per suspect. \
Note what is still open. Under 200 words. \
End your verdict with a single line starting with "In conclusion:" that names \
every suspect you concluded is responsible and states the one decisive reason — \
keep the reason in plain simple language anyone can understand, no jargon."""


def set_collection(col) -> None:
    global _agent
    _set_tools_collection(col)
    llm = ChatOpenAI(model="gpt-5.4-mini", streaming=True)
    _agent = create_agent(
        llm,
        tools=[retrieve_documents, grade_relevance],
        system_prompt=DETECTIVE_PROMPT,
    )


def _stream_detective() -> Generator:
    question = CASE["questions"]["detective"]

    print("\n" + "="*60)
    print("🔍 DETECTIVE ARYAN SHARMA — STARTING INVESTIGATION")
    print("="*60)
    print(f"Question: {question[:120]}...")
    print("="*60 + "\n")

    step = 0
    for chunk in _agent.stream(
        {"messages": [HumanMessage(content=question)]},
        stream_mode="updates",
    ):
        # Print agent reasoning and tool calls to terminal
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
                        print(f"  → [{step}] {tool_name}({query[:80]})")
                else:
                    verdict = _text(getattr(msg, "content", "")).strip()
                    if verdict:
                        print(f"\n📋 VERDICT:\n{verdict[:500]}\n")

        if "tools" in chunk:
            for msg in chunk["tools"].get("messages", []):
                content = str(getattr(msg, "content", ""))
                if content:
                    print(f"     ↳ Result snippet: {content[:120].strip()}...")

        for event in map_langgraph_chunk(chunk):
            yield event

    yield sse("done", "")
    print("\n" + "="*60)
    print("✅ DETECTIVE ARYAN SHARMA — INVESTIGATION COMPLETE")
    print("="*60 + "\n")


@router.get("/detective/stream")
async def detective_stream():
    return StreamingResponse(
        _stream_detective(),
        media_type="text/event-stream",
        headers={
            "Cache-Control": "no-cache",
            "X-Accel-Buffering": "no",
            "Connection": "keep-alive",
        },
    )
