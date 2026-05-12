"""
Multimodal reasoning using GPT-4o vision.
Handles image loading, base64 encoding, and cross-modal queries.
"""
import base64
from pathlib import Path
from openai import OpenAI

_client = None


def _get_client() -> OpenAI:
    global _client
    if _client is None:
        _client = OpenAI()
    return _client


def encode_image(image_path: str) -> tuple[str, str]:
    """Returns (base64_data, mime_type)."""
    path = Path(image_path)
    ext = path.suffix.lower().lstrip(".")
    mime = "image/png" if ext == "png" else "image/jpeg"
    with open(path, "rb") as f:
        return base64.b64encode(f.read()).decode("utf-8"), mime


def reason_over_image_and_text(
    question: str,
    image_path: str,
    text_context: str,
) -> str:
    """
    Ask GPT-4o to reason across an image and text context together.
    This is the cross-modal reasoning capability.
    """
    image_data, mime = encode_image(image_path)

    response = _get_client().chat.completions.create(
        model="gpt-4o",
        messages=[
            {
                "role": "system",
                "content": (
                    "You are a precise forensic investigator specialising in art crime cases. "
                    "You reason across visual content (charts, floor plans, photos) and text together. "
                    "When answering, explicitly reference specific values from both the image and the text."
                ),
            },
            {
                "role": "user",
                "content": [
                    {
                        "type": "image_url",
                        "image_url": {"url": f"data:{mime};base64,{image_data}"},
                    },
                    {
                        "type": "text",
                        "text": (
                            f"Text context from knowledge base:\n{text_context}\n\n"
                            f"Question: {question}\n\n"
                            "Answer using BOTH the image/chart AND the text context above. "
                            "Reference specific values from the chart where relevant."
                        ),
                    },
                ],
            },
        ],
        max_tokens=600,
    )
    return response.choices[0].message.content


def extract_image_paths_from_results(query_results: dict) -> list[str]:
    """Extract image file paths from ChromaDB query results metadata."""
    paths = []
    if not query_results.get("metadatas"):
        return paths
    for meta_list in query_results["metadatas"]:
        for meta in meta_list:
            if meta.get("type") == "image" and meta.get("image_path"):
                paths.append(meta["image_path"])
    return paths
