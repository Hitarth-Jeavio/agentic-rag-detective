"""
Ingest the heist case documents and images into ChromaDB (collection: heist_case).
Run once before the demo:
  cd /home/hitarthpatel/docs/presentation/demo
  python knowledge_base/ingest_heist.py
"""
import os
import sys
import base64
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))
from agent.vector_store import get_client, get_or_create_collection, add_documents

try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass

from openai import OpenAI

HEIST_DIR = Path(__file__).parent / "heist"
IMAGES_DIR = HEIST_DIR / "images"
CHROMA_DIR = os.getenv("CHROMA_PERSIST_DIR", str(Path(__file__).parent.parent / "chroma_db"))
COLLECTION_NAME = "heist_case"

_openai = None


def _get_openai() -> OpenAI:
    global _openai
    if _openai is None:
        _openai = OpenAI()
    return _openai


def chunk_text(text: str, chunk_size: int = 500, overlap: int = 50) -> list[str]:
    words = text.split()
    chunks, i = [], 0
    while i < len(words):
        chunks.append(" ".join(words[i: i + chunk_size]))
        i += chunk_size - overlap
    return chunks


def describe_image(image_path: Path) -> str:
    with open(image_path, "rb") as f:
        b64 = base64.b64encode(f.read()).decode("utf-8")
    mime = "image/png" if image_path.suffix.lower() == ".png" else "image/jpeg"
    resp = _get_openai().chat.completions.create(
        model="gpt-5.4-mini",
        messages=[{
            "role": "user",
            "content": [
                {"type": "image_url", "image_url": {"url": f"data:{mime};base64,{b64}"}},
                {
                    "type": "text",
                    "text": (
                        "You are a forensic analyst describing evidence for Case #MCP-CIU-2025-001 "
                        "— the theft of 'The Nilgiri Taj' at Mumbai Institute of Fine Arts. "
                        "Describe this image in complete investigative detail. Extract every label, "
                        "name, badge number, timestamp, room number, stain, marking, and annotation visible. "
                        "For floor plans: describe exact room adjacencies, access routes, door labels, "
                        "key-holder annotations, and any highlighted theft route. "
                        "For CCTV images: describe the person's build, clothing, any visible garments "
                        "underneath, what they are carrying, vehicles in background, and the timestamp. "
                        "For forensic photographs: describe every evidence tag, label, stain, "
                        "embroidered text, case reference number, and what the item proves. "
                        "Be extremely precise — an AI detective will use this description to identify "
                        "the culprit and eliminate other suspects."
                    ),
                },
            ],
        }],
    )
    return resp.choices[0].message.content


def ingest_all():
    chroma = get_client(CHROMA_DIR)
    collection = get_or_create_collection(chroma, COLLECTION_NAME)

    # Clear existing documents in this collection so re-runs are idempotent
    existing = collection.get()
    if existing["ids"]:
        collection.delete(ids=existing["ids"])
        print(f"Cleared {len(existing['ids'])} existing documents from '{COLLECTION_NAME}'")

    documents, metadatas, ids = [], [], []
    counter = 0

    # Text documents
    for md_file in sorted(HEIST_DIR.glob("*.md")):
        text = md_file.read_text(encoding="utf-8")
        chunks = chunk_text(text)
        print(f"Ingesting {md_file.name}: {len(chunks)} chunks")
        for i, chunk in enumerate(chunks):
            documents.append(chunk)
            metadatas.append({"source": md_file.name, "type": "text", "chunk": i})
            ids.append(f"heist_{md_file.stem}_chunk_{i}")
            counter += 1

    # Images
    if IMAGES_DIR.exists():
        for img_file in sorted(IMAGES_DIR.glob("*.png")) + sorted(IMAGES_DIR.glob("*.jpg")):
            print(f"Describing image: {img_file.name} (GPT-5.4-mini vision)...")
            description = describe_image(img_file)
            documents.append(description)
            metadatas.append({
                "source": img_file.name,
                "type": "image",
                "image_path": str(img_file.absolute()),
                "chunk": 0,
            })
            ids.append(f"heist_{img_file.stem}_image_0")
            counter += 1
            print(f"  → {description[:100]}...")

    add_documents(collection, documents, metadatas, ids)
    print(f"\nDone: {counter} items ingested into collection '{COLLECTION_NAME}'")
    print(f"ChromaDB at: {CHROMA_DIR}")


if __name__ == "__main__":
    ingest_all()
