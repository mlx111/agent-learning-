from __future__ import annotations

from dataclasses import dataclass

from paper_writer_agent.core.state import DocumentChunk
from paper_writer_agent.retrieval.vector_store import LocalVectorStore


@dataclass
class RetrievalHit:
    chunk: DocumentChunk
    score: float


class EvidenceRetriever:
    def __init__(self, vector_store: LocalVectorStore, top_k: int = 5):
        self.vector_store = vector_store
        self.top_k = top_k

    def retrieve(self, query: str, project_id: str, top_k: int | None = None) -> list[RetrievalHit]:
        limit = top_k or self.top_k
        results = self.vector_store.query(query=query, project_id=project_id, k=limit)
        return [RetrievalHit(chunk=chunk, score=score) for chunk, score in results]
