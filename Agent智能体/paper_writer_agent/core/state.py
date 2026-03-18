from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime
from typing import Optional

from paper_writer_agent.citation.bibtex import BibTeXBuilder
from paper_writer_agent.citation.ieee import IEEECitationFormatter


@dataclass
class SourceDocument:
    source_id: str
    title: str
    authors: list[str]
    year: str
    text: str
    path: str


@dataclass
class DocumentChunk:
    chunk_id: str
    source_id: str
    text: str
    metadata: dict[str, str] = field(default_factory=dict)
    page: Optional[int] = None


@dataclass
class Evidence:
    chunk_id: str
    quote: str
    reason: str
    confidence: float
    source_citation_key: str


@dataclass
class ParagraphDraft:
    section_id: str
    paragraph_text: str
    evidence_list: list[Evidence] = field(default_factory=list)
    citation_markers: list[str] = field(default_factory=list)


@dataclass
class SectionSpec:
    section_id: str
    heading: str
    objective: str
    target_paragraphs: int = 2


@dataclass
class OutlinePlan:
    title: str
    research_question: str
    sections: list[SectionSpec]
    target_venue_style: str = "IEEE"

    def get_section(self, section_id: str) -> Optional[SectionSpec]:
        for section in self.sections:
            if section.section_id == section_id:
                return section
        return None


@dataclass
class IngestReport:
    project_id: str
    ingested_files: list[str] = field(default_factory=list)
    skipped_files: list[str] = field(default_factory=list)
    total_sources: int = 0
    total_chunks: int = 0
    errors: list[str] = field(default_factory=list)


@dataclass
class RevisedText:
    original_text: str
    revised_text: str
    mode: str
    notes: list[str] = field(default_factory=list)


@dataclass
class ExportArtifacts:
    project_id: str
    manuscript_path: str
    bibtex_path: str


@dataclass
class ProjectState:
    project_id: str
    name: str
    root_dir: str
    created_at: datetime = field(default_factory=datetime.utcnow)
    topic: str = ""
    sources: dict[str, SourceDocument] = field(default_factory=dict)
    chunks: dict[str, DocumentChunk] = field(default_factory=dict)
    outline: Optional[OutlinePlan] = None
    section_drafts: dict[str, list[ParagraphDraft]] = field(default_factory=dict)
    source_to_citation: dict[str, str] = field(default_factory=dict)
    citation_formatter: IEEECitationFormatter = field(default_factory=IEEECitationFormatter)
    bib_builder: BibTeXBuilder = field(default_factory=BibTeXBuilder)
