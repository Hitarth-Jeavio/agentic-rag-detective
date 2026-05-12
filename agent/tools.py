"""
LangChain tools wrapping the vector store retrieval and multimodal reasoning.
These are the tools the agent can choose to call.
"""
from langchain_core.tools import tool
from langchain_openai import ChatOpenAI
from pydantic import BaseModel, Field
import chromadb
import os


_collection: chromadb.Collection | None = None


def set_collection(collection: chromadb.Collection) -> None:
    global _collection
    _collection = collection


class RetrieveInput(BaseModel):
    query: str = Field(description="The search query to retrieve relevant documents")
    n_results: int = Field(default=4, description="Number of results to retrieve")


class GradeInput(BaseModel):
    question: str = Field(description="The original question")
    context: str = Field(description="The retrieved context to grade")


class ImageQueryInput(BaseModel):
    query: str = Field(description="Query to find relevant image/chart content")


@tool("retrieve_documents", args_schema=RetrieveInput)
def retrieve_documents(query: str, n_results: int = 4) -> str:
    """Retrieve relevant text documents from the knowledge base using semantic search."""
    if _collection is None:
        return "Error: collection not initialized."
    if _collection.count() == 0:
        return "Error: knowledge base is empty. Run the ingest script first."
    try:
        results = _collection.query(query_texts=[query], n_results=n_results)
    except Exception as e:
        return f"Error querying knowledge base: {e}"
    if not results["documents"] or not results["documents"][0]:
        return "No relevant documents found."
    docs = results["documents"][0]
    sources = [m.get("source", "unknown") for m in results["metadatas"][0]]
    formatted = []
    for doc, source in zip(docs, sources):
        formatted.append(f"[Source: {source}]\n{doc}")
    return "\n\n---\n\n".join(formatted)


@tool("grade_relevance", args_schema=GradeInput)
def grade_relevance(question: str, context: str) -> str:
    """
    Grade whether the retrieved context actually answers the question.
    Returns a score (0.0-1.0) and explanation. Use this before finalizing answers.
    """
    llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)
    prompt = (
        f"Question: {question}\n\n"
        f"Retrieved context:\n{context}\n\n"
        "Score how relevant this context is to answering the question. "
        "Return a JSON object with keys: 'score' (0.0 to 1.0), "
        "'is_sufficient' (true/false), 'reason' (one sentence). "
        "A score below 0.6 means the context should be re-retrieved."
    )
    response = llm.invoke(prompt)
    return response.content


@tool("retrieve_image_context", args_schema=ImageQueryInput)
def retrieve_image_context(query: str) -> str:
    """
    Find chart or image content in the knowledge base.
    Returns the image description AND the image file path for visual reasoning.
    Call this separately for each type of visual evidence you need:
    floor plan, CCTV footage, lab coat forensic evidence.
    """
    if _collection is None:
        return "Error: collection not initialized."
    try:
        results = _collection.query(
            query_texts=[query],
            n_results=3,
            where={"type": "image"},
        )
    except Exception as e:
        return f"No images found: {e}"
    if not results["documents"] or not results["documents"][0]:
        return "No relevant images found."
    output = []
    for doc, meta in zip(results["documents"][0], results["metadatas"][0]):
        path = meta.get("image_path", "")
        output.append(f"IMAGE_PATH: {path}\nDESCRIPTION: {doc}")
    return "\n\n".join(output)
