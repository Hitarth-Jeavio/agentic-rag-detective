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


def query(
    collection: chromadb.Collection,
    query_text: str,
    n_results: int = 4,
    where: dict | None = None,
) -> dict:
    kwargs = {"query_texts": [query_text], "n_results": n_results}
    if where:
        kwargs["where"] = where
    return collection.query(**kwargs)


def query_by_image_description(
    collection: chromadb.Collection,
    image_description: str,
    n_results: int = 2,
) -> dict:
    return collection.query(
        query_texts=[image_description],
        n_results=n_results,
        where={"type": "image"},
    )
