"""
Ingest the heist case documents and images into ChromaDB (collection: heist_case).
Run once before the demo:
  cd /home/hitarthpatel/docs/presentation/demo
  python knowledge_base/ingest_heist.py

Uses gemini-embedding-2 for all embeddings (text + images in a shared 3072-dim space).
Requires GEMINI_API_KEY in environment.
"""
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))
from agent.vector_store import get_client, get_or_create_collection, add_with_embeddings
from agent.gemini_embed import embed_text, embed_image

try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass

HEIST_DIR = Path(__file__).parent / "heist"
IMAGES_DIR = HEIST_DIR / "images"
CHROMA_DIR = os.getenv("CHROMA_PERSIST_DIR", str(Path(__file__).parent.parent / "chroma_db"))
COLLECTION_NAME = "heist_case"


def chunk_text(text: str, chunk_size: int = 500, overlap: int = 50) -> list[str]:
    words = text.split()
    chunks, i = [], 0
    while i < len(words):
        chunks.append(" ".join(words[i: i + chunk_size]))
        i += chunk_size - overlap
    return chunks


def ingest_all():
    chroma = get_client(CHROMA_DIR)

    # Delete and recreate so the dimension (3072) is set correctly on the first add.
    # A simple document-clear keeps the old 384-dim metadata and rejects gemini vectors.
    try:
        old = chroma.get_collection(COLLECTION_NAME)
        count = old.count()
        chroma.delete_collection(COLLECTION_NAME)
        print(f"Dropped collection '{COLLECTION_NAME}' ({count} documents)")
    except Exception:
        pass
    collection = get_or_create_collection(chroma, COLLECTION_NAME)

    embeddings, documents, metadatas, ids = [], [], [], []
    counter = 0

    # Text documents — embed with gemini-embedding-2
    for md_file in sorted(HEIST_DIR.glob("*.md")):
        text = md_file.read_text(encoding="utf-8")
        chunks = chunk_text(text)
        print(f"Ingesting {md_file.name}: {len(chunks)} chunks")
        for i, chunk in enumerate(chunks):
            print(f"  Embedding chunk {i+1}/{len(chunks)}...", end="\r")
            embeddings.append(embed_text(chunk))
            documents.append(chunk)
            metadatas.append({"source": md_file.name, "type": "text", "chunk": i})
            ids.append(f"heist_{md_file.stem}_chunk_{i}")
            counter += 1
        print()

    # Images — embed raw bytes directly with gemini-embedding-2 (no caption needed)
    if IMAGES_DIR.exists():
        for img_file in sorted(IMAGES_DIR.glob("*.png")) + sorted(IMAGES_DIR.glob("*.jpg")):
            print(f"Embedding image: {img_file.name} (gemini-embedding-2 multimodal)...")
            embedding = embed_image(img_file)
            embeddings.append(embedding)
            documents.append(f"[visual evidence: {img_file.name}]")
            metadatas.append({
                "source": img_file.name,
                "type": "image",
                "image_path": str(img_file.absolute()),
                "chunk": 0,
            })
            ids.append(f"heist_{img_file.stem}_image_0")
            counter += 1

    add_with_embeddings(collection, embeddings, documents, metadatas, ids)
    print(f"\nDone: {counter} items ingested into collection '{COLLECTION_NAME}'")
    print(f"ChromaDB at: {CHROMA_DIR}")


if __name__ == "__main__":
    ingest_all()
