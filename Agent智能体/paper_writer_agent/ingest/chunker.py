from __future__ import annotations

import hashlib

from paper_writer_agent.core.state import DocumentChunk, SourceDocument


def _build_chunk_id(source_id: str, index: int, text: str) -> str:
    md5 = hashlib.md5()
    md5.update(source_id.encode("utf-8"))
    md5.update(str(index).encode("utf-8"))
    md5.update(text[:200].encode("utf-8", errors="ignore"))
    return md5.hexdigest()


def chunk_text(text: str, chunk_size: int, overlap: int) -> list[str]:
    if chunk_size <= 0:
        raise ValueError("chunk_size must be positive.")
    if overlap < 0:
        raise ValueError("overlap must be non-negative.")
    if overlap >= chunk_size:
        raise ValueError("overlap must be smaller than chunk_size.")

    chunks: list[str] = []
    start = 0
    length = len(text)
    while start < length:
        end = min(start + chunk_size, length)
        piece = text[start:end].strip()
        if piece:
            chunks.append(piece)
        if end >= length:
            break
        start = end - overlap
    return chunks


def chunk_source(source: SourceDocument, chunk_size: int, overlap: int) -> list[DocumentChunk]:
    segments = chunk_text(source.text, chunk_size=chunk_size, overlap=overlap)
    chunks: list[DocumentChunk] = []
    for idx, segment in enumerate(segments, start=1):
        chunk_id = _build_chunk_id(source.source_id, idx, segment)
        chunks.append(
            DocumentChunk(
                chunk_id=chunk_id,
                source_id=source.source_id,
                text=segment,
                metadata={
                    "title": source.title,
                    "year": source.year,
                    "source_path": source.path,
                    "chunk_index": str(idx),
                },
            )
        )
    return chunks
