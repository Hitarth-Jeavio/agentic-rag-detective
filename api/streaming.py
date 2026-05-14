"""
SSE helpers and LangGraph stream chunk mapper.
"""
import json
from typing import Generator
from langchain_core.messages import AIMessage, ToolMessage, AIMessageChunk


def sse(event_type: str, content: str) -> str:
    """Format a single SSE data event."""
    payload = json.dumps({"type": event_type, "content": content})
    return f"data: {payload}\n\n"


def _text(content) -> str:
    """Normalise AIMessage content to a plain string regardless of format."""
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        return "".join(
            block.get("text", "") if isinstance(block, dict) else str(block)
            for block in content
        )
    return str(content) if content else ""


def map_langgraph_chunk(chunk: dict) -> list[str]:
    """
    Map a LangGraph stream chunk (stream_mode='updates') to a list of SSE strings.

    LangGraph 'updates' mode yields dicts with keys matching the node that just ran.
    We care about two nodes:
      - "agent": contains AI messages (reasoning, tool calls, final answers)
      - "tools": contains ToolMessage results
    """
    events: list[str] = []

    if "model" in chunk:
        messages = chunk["model"].get("messages", [])
        for msg in messages:
            if isinstance(msg, (AIMessage, AIMessageChunk)):
                if msg.tool_calls:
                    # Emit reasoning text before the tool call if present
                    reasoning = _text(msg.content).strip()
                    if reasoning:
                        events.append(sse("thinking", reasoning))

                    for tc in msg.tool_calls:
                        tool_name = tc.get("name", "")
                        args = tc.get("args", {})
                        # Try common argument names in priority order
                        query = (
                            args.get("query")
                            or args.get("question")
                            or args.get("context")
                            or ""
                        )

                        if tool_name == "grade_relevance":
                            events.append(sse("grading", "Grading evidence relevance..."))
                        elif tool_name == "retrieve_image_context":
                            events.append(sse("visual", f"Searching visual evidence: {query}"))
                        else:
                            # retrieve_documents or any other search tool
                            events.append(sse("searching", query))

                else:
                    # No tool calls → this is the final answer
                    verdict = _text(msg.content).strip()
                    if verdict:
                        events.append(sse("verdict", verdict))

    elif "tools" in chunk:
        messages = chunk["tools"].get("messages", [])
        for msg in messages:
            if isinstance(msg, ToolMessage):
                content = str(msg.content)
                tool_name = getattr(msg, "name", "") or ""

                if tool_name == "retrieve_image_context" or "IMAGE_PATH:" in content:
                    lines = content.split("\n")
                    desc = next(
                        (
                            line.replace("DESCRIPTION: ", "")
                            for line in lines
                            if line.startswith("DESCRIPTION:")
                        ),
                        content[:300],
                    )
                    events.append(sse("visual", f"Visual evidence found: {desc[:300]}"))

                elif tool_name == "grade_relevance":
                    try:
                        grade = json.loads(content)
                        score = grade.get("score", "?")
                        sufficient = grade.get("is_sufficient", False)
                        reason = grade.get("reason", "")
                        label = "Sufficient" if sufficient else "Insufficient"
                        score_str = f"{score:.2f}" if isinstance(score, float) else str(score)
                        grading_msg = f"{label} (score {score_str}) — {reason}"
                    except Exception:
                        grading_msg = content.replace("\n", " ").strip()[:200]
                    events.append(sse("grading", grading_msg))
                    if "false" in content.lower() and "is_sufficient" in content.lower():
                        events.append(
                            sse(
                                "requery",
                                "Evidence insufficient — re-opening search with refined query...",
                            )
                        )

                else:
                    snippet = content[:400].strip()
                    if snippet:
                        events.append(sse("evidence", snippet))

    return events
