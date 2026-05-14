import chromadb
from chromadb.config import Settings
import os


def get_client(persist_dir: str = "./chroma_db") -> chromadb.ClientAPI:
    return chromadb.PersistentClient(
        path=persist_dir,
        settings=Settings(anonymized_telemetry=False),
    )


def get_or_create_collection(
    client: chromadb.ClientAPI,
    name: str = "knowledge_base",
) -> chromadb.Collection:
    return client.get_or_create_collection(
        name=name,
        metadata={"hnsw:space": "cosine"},
    )


def add_documents(
    collection: chromadb.Collection,
    documents: list[str],
    metadatas: list[dict],
    ids: list[str],
) -> None:
    collection.add(documents=documents, metadatas=metadatas, ids=ids)


def add_with_embeddings(
    collection: chromadb.Collection,
    embeddings: list[list[float]],
    documents: list[str],
    metadatas: list[dict],
    ids: list[str],
) -> None:
    """Add documents with precomputed embeddings (bypasses ChromaDB's built-in embedder)."""
    collection.add(
        embeddings=embeddings,
        documents=documents,
        metadatas=metadatas,
        ids=ids,
    )


def query(
    collection: chromadb.Collection,
    query_embedding: list[float],
    n_results: int = 4,
    where: dict | None = None,
) -> dict:
    kwargs = {"query_embeddings": [query_embedding], "n_results": n_results}
    if where:
        kwargs["where"] = where
    return collection.query(**kwargs)


def query_by_image(
    collection: chromadb.Collection,
    query_embedding: list[float],
    n_results: int = 2,
) -> dict:
    return collection.query(
        query_embeddings=[query_embedding],
        n_results=n_results,
        where={"type": "image"},
    )
