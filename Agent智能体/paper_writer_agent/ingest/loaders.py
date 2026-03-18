from __future__ import annotations

import hashlib
import re
from pathlib import Path

from paper_writer_agent.core.state import SourceDocument


class DocumentLoadError(RuntimeError):
    pass


def _extract_year(text: str, fallback: str = "n.d.") -> str:
    match = re.search(r"\b(19|20)\d{2}\b", text)
    if match:
        return match.group(0)
    return fallback


def _extract_title(text: str, file_path: Path) -> str:
    lines = [line.strip() for line in text.splitlines() if line.strip()]
    if not lines:
        return file_path.stem
    candidate = lines[0]
    if len(candidate) > 140:
        return file_path.stem
    return candidate


def _build_source_id(path: Path, text: str) -> str:
    md5 = hashlib.md5()
    md5.update(str(path.resolve()).encode("utf-8"))
    md5.update(text[:8000].encode("utf-8", errors="ignore"))
    return md5.hexdigest()


def _load_txt(file_path: Path) -> str:
    return file_path.read_text(encoding="utf-8", errors="ignore")


def _load_pdf(file_path: Path) -> str:
    try:
        from pypdf import PdfReader
    except Exception as exc:  # pragma: no cover
        raise DocumentLoadError("pypdf is required for PDF ingestion.") from exc

    reader = PdfReader(str(file_path))
    pages: list[str] = []
    for page in reader.pages:
        pages.append(page.extract_text() or "")
    return "\n".join(pages)


def load_document(file_path: str) -> SourceDocument:
    path = Path(file_path)
    if not path.exists() or not path.is_file():
        raise DocumentLoadError(f"File not found: {file_path}")

    suffix = path.suffix.lower()
    if suffix == ".txt":
        text = _load_txt(path)
    elif suffix == ".pdf":
        text = _load_pdf(path)
    else:
        raise DocumentLoadError(f"Unsupported file extension: {suffix}")

    text = text.strip()
    if not text:
        raise DocumentLoadError(f"File has no readable text: {file_path}")

    title = _extract_title(text, path)
    year = _extract_year(text)
    source_id = _build_source_id(path, text)
    return SourceDocument(
        source_id=source_id,
        title=title,
        authors=["Unknown"],
        year=year,
        text=text,
        path=str(path.resolve()),
    )


def load_documents(file_paths: list[str]) -> tuple[list[SourceDocument], list[str]]:
    docs: list[SourceDocument] = []
    errors: list[str] = []

    for file_path in file_paths:
        try:
            docs.append(load_document(file_path))
        except Exception as exc:
            errors.append(f"{file_path}: {exc}")

    return docs, errors
