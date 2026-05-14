"""
Multimodal embedding utilities using gemini-embedding-2.
Embeds text and raw image bytes into a shared 3072-dim vector space.
Requires GEMINI_API_KEY in environment.
"""
import os
from pathlib import Path

from google import genai
from google.genai import types

MODEL = "gemini-embedding-2"

_client: genai.Client | None = None


def _get_client() -> genai.Client:
    global _client
    if _client is None:
        _client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])
    return _client


def embed_text(text: str) -> list[float]:
    """Embed a text string into the shared multimodal vector space."""
    result = _get_client().models.embed_content(model=MODEL, contents=text)
    return result.embeddings[0].values


def embed_image(image_path: str | Path) -> list[float]:
    """Embed a raw image file directly — no caption needed."""
    path = Path(image_path)
    mime = "image/png" if path.suffix.lower() == ".png" else "image/jpeg"
    with open(path, "rb") as f:
        img_bytes = f.read()
    result = _get_client().models.embed_content(
        model=MODEL,
        contents=[types.Part.from_bytes(data=img_bytes, mime_type=mime)],
    )
    return result.embeddings[0].values
