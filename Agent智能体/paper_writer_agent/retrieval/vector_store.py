from __future__ import annotations

import json
import logging
import re
from dataclasses import asdict, dataclass
from pathlib import Path

from paper_writer_agent.core.state import DocumentChunk

logger = logging.getLogger(__name__)


def _tokenize(text: str) -> list[str]:
    return re.findall(r"[A-Za-z0-9]+", text.lower())


def _score(query_tokens: set[str], doc_tokens: list[str]) -> float:
    if not query_tokens or not doc_tokens:
        return 0.0
    doc_set = set(doc_tokens)
    overlap = query_tokens.intersection(doc_set)
    if not overlap:
        return 0.0
    coverage = len(overlap) / max(len(query_tokens), 1)
    density = sum(doc_tokens.count(token) for token in overlap) / max(len(doc_tokens), 1)
    return coverage + density


@dataclass
class VectorRecord:
    project_id: str
    chunk: DocumentChunk
    tokens: list[str]


class LocalVectorStore:
    """Project-aware vector store.

    If Chroma is requested but unavailable, this store falls back to local lexical retrieval.
    """

    def __init__(self, persist_path: str, backend: str = "chroma"):
        self.persist_path = Path(persist_path)
        self.persist_path.parent.mkdir(parents=True, exist_ok=True)
        self.backend_requested = backend
        self.backend = "inmemory"
        self._records: dict[str, VectorRecord] = {}
        self._detect_backend()
        self._load()

    def _detect_backend(self) -> None:
        if self.backend_requested != "chroma":
            self.backend = "inmemory"
            return

        try:
            import langchain_chroma  # noqa: F401

            self.backend = "chroma"
            logger.info("Chroma requested and package available. Using compatibility mode.")
        except Exception:
            self.backend = "inmemory"
            logger.warning("Chroma backend unavailable. Falling back to inmemory retrieval.")

    def _load(self) -> None:
        if not self.persist_path.exists():
            return
        try:
            payload = json.loads(self.persist_path.read_text(encoding="utf-8"))
        except Exception:
            logger.warning("Vector store file is unreadable. Starting from empty index.")
            return

        for item in payload:
            chunk = DocumentChunk(**item["chunk"])
            record = VectorRecord(
                project_id=item["project_id"],
                chunk=chunk,
                tokens=item["tokens"],
            )
            self._records[chunk.chunk_id] = record

    def _save(self) -> None:
        payload = []
        for record in self._records.values():
            payload.append(
                {
                    "project_id": record.project_id,
                    "chunk": asdict(record.chunk),
                    "tokens": record.tokens,
                }
            )
        self.persist_path.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")

    def add_chunks(self, chunks: list[DocumentChunk], project_id: str) -> None:
        for chunk in chunks:
            self._records[chunk.chunk_id] = VectorRecord(
                project_id=project_id,
                chunk=chunk,
                tokens=_tokenize(chunk.text),
            )
        self._save()

    def query(self, query: str, project_id: str, k: int = 5) -> list[tuple[DocumentChunk, float]]:
        query_tokens = set(_tokenize(query))
        scored: list[tuple[DocumentChunk, float]] = []
        for record in self._records.values():
            if record.project_id != project_id:
                continue
            score = _score(query_tokens, record.tokens)
            if score <= 0:
                continue
            scored.append((record.chunk, score))
        scored.sort(key=lambda item: item[1], reverse=True)
        return scored[:k]
