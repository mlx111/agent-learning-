from __future__ import annotations

import ast
import copy
import logging
import uuid
from datetime import datetime
from pathlib import Path

from paper_writer_agent.agents.planner import PlannerAgent
from paper_writer_agent.agents.reviser import ReviserAgent
from paper_writer_agent.agents.writer import WriterAgent
from paper_writer_agent.citation.bibtex import BibEntry
from paper_writer_agent.core.state import (
    ExportArtifacts,
    IngestReport,
    OutlinePlan,
    ParagraphDraft,
    ProjectState,
    RevisedText,
)
from paper_writer_agent.export.markdown_exporter import export_project_markdown
from paper_writer_agent.ingest.chunker import chunk_source
from paper_writer_agent.ingest.loaders import load_documents
from paper_writer_agent.models.qwen_client import LLMStatus, QwenClient
from paper_writer_agent.retrieval.retriever import EvidenceRetriever
from paper_writer_agent.retrieval.vector_store import LocalVectorStore

logger = logging.getLogger(__name__)

DEFAULT_SETTINGS = {
    "project": {
        "name": "paper_writer_agent",
        "storage_root": "runtime",
    },
    "ingest": {
        "allowed_extensions": ["txt", "pdf"],
        "chunk_size": 900,
        "chunk_overlap": 150,
    },
    "retrieval": {
        "backend": "chroma",
        "top_k": 5,
    },
    "writer": {
        "min_evidence_per_paragraph": 1,
        "max_evidence_per_paragraph": 3,
        "default_paragraphs_per_section": 2,
    },
    "citation": {
        "style": "IEEE",
    },
    "llm": {
        "provider": "tongyi",
        "enabled": True,
        "model_name": "qwen-plus",
        "temperature": 0.2,
    },
}


def _deep_merge(base: dict, override: dict) -> dict:
    merged = copy.deepcopy(base)
    for key, value in override.items():
        if isinstance(value, dict) and isinstance(merged.get(key), dict):
            merged[key] = _deep_merge(merged[key], value)
        else:
            merged[key] = value
    return merged


def _parse_yaml_scalar(raw: str):
    lowered = raw.lower()
    if lowered in ("true", "false"):
        return lowered == "true"
    if lowered in ("null", "none"):
        return None
    if raw.startswith("[") and raw.endswith("]"):
        try:
            return ast.literal_eval(raw)
        except Exception:
            return raw
    if raw.startswith("'") and raw.endswith("'"):
        return raw[1:-1]
    if raw.startswith('"') and raw.endswith('"'):
        return raw[1:-1]
    try:
        if "." in raw:
            return float(raw)
        return int(raw)
    except Exception:
        return raw


def _load_simple_yaml(path: Path) -> dict:
    root: dict = {}
    stack: list[tuple[int, dict]] = [(-1, root)]

    for original_line in path.read_text(encoding="utf-8").splitlines():
        line = original_line.rstrip()
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        indent = len(line) - len(line.lstrip(" "))
        stripped = line.strip()
        if ":" not in stripped:
            continue
        key, _, value = stripped.partition(":")
        key = key.strip()
        value = value.strip()

        while stack and indent <= stack[-1][0]:
            stack.pop()
        parent = stack[-1][1]

        if value == "":
            child: dict = {}
            parent[key] = child
            stack.append((indent, child))
        else:
            parent[key] = _parse_yaml_scalar(value)

    return root


class Orchestrator:
    def __init__(self, settings_path: str | None = None):
        self.base_dir = Path(__file__).resolve().parents[1]
        self.settings = self._load_settings(settings_path)

        storage_root = Path(self.settings["project"]["storage_root"])
        if not storage_root.is_absolute():
            storage_root = self.base_dir / storage_root
        self.storage_root = storage_root
        self.storage_root.mkdir(parents=True, exist_ok=True)

        vector_path = self.storage_root / "vector_store.json"
        self.vector_store = LocalVectorStore(
            persist_path=str(vector_path),
            backend=self.settings["retrieval"]["backend"],
        )
        self.retriever = EvidenceRetriever(
            vector_store=self.vector_store,
            top_k=int(self.settings["retrieval"]["top_k"]),
        )

        llm_cfg = self.settings.get("llm", {})
        self.llm_client = QwenClient(
            model_name=str(llm_cfg.get("model_name", "qwen-plus")),
            temperature=float(llm_cfg.get("temperature", 0.2)),
            enabled=bool(llm_cfg.get("enabled", True)),
        )

        self.planner = PlannerAgent(llm_client=self.llm_client)
        self.writer = WriterAgent(
            retriever=self.retriever,
            min_evidence_per_paragraph=int(self.settings["writer"]["min_evidence_per_paragraph"]),
            max_evidence_per_paragraph=int(self.settings["writer"]["max_evidence_per_paragraph"]),
            llm_client=self.llm_client,
        )
        self.reviser = ReviserAgent(llm_client=self.llm_client)
        self.projects: dict[str, ProjectState] = {}

    def _load_settings(self, settings_path: str | None) -> dict:
        if settings_path:
            path = Path(settings_path)
        else:
            path = self.base_dir / "config" / "settings.yaml"

        if not path.exists():
            return copy.deepcopy(DEFAULT_SETTINGS)

        try:
            import yaml

            loaded = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
            return _deep_merge(DEFAULT_SETTINGS, loaded)
        except Exception as exc:
            logger.info("PyYAML unavailable or invalid YAML, trying fallback parser: %s", exc)
            try:
                loaded = _load_simple_yaml(path)
                return _deep_merge(DEFAULT_SETTINGS, loaded)
            except Exception as fallback_exc:
                logger.warning("Fallback parser failed, using defaults: %s", fallback_exc)
                return copy.deepcopy(DEFAULT_SETTINGS)

    def llm_status(self) -> LLMStatus:
        return self.llm_client.status()

    def create_project(self, name: str | None = None) -> str:
        project_id = datetime.utcnow().strftime("%Y%m%d%H%M%S") + "_" + uuid.uuid4().hex[:8]
        project_name = name or f"paper_project_{project_id[-4:]}"
        root_dir = self.storage_root / "projects" / project_id
        root_dir.mkdir(parents=True, exist_ok=True)

        state = ProjectState(
            project_id=project_id,
            name=project_name,
            root_dir=str(root_dir.resolve()),
        )
        self.projects[project_id] = state
        return project_id

    def get_project(self, project_id: str) -> ProjectState:
        if project_id not in self.projects:
            raise KeyError(f"Unknown project_id: {project_id}")
        return self.projects[project_id]

    def ingest(self, files: list[str], project_id: str) -> IngestReport:
        project = self.get_project(project_id)
        report = IngestReport(project_id=project_id)
        allowed = {ext.lower().lstrip(".") for ext in self.settings["ingest"]["allowed_extensions"]}

        valid_paths: list[str] = []
        for file_path in files:
            suffix = Path(file_path).suffix.lower().lstrip(".")
            if suffix not in allowed:
                report.skipped_files.append(file_path)
                report.errors.append(f"Unsupported extension: {file_path}")
                continue
            valid_paths.append(file_path)

        docs, errors = load_documents(valid_paths)
        report.errors.extend(errors)

        chunk_size = int(self.settings["ingest"]["chunk_size"])
        chunk_overlap = int(self.settings["ingest"]["chunk_overlap"])

        for source in docs:
            if source.source_id in project.sources:
                report.skipped_files.append(source.path)
                continue

            chunks = chunk_source(source=source, chunk_size=chunk_size, overlap=chunk_overlap)
            self.vector_store.add_chunks(chunks, project_id=project.project_id)
            project.sources[source.source_id] = source
            # keep a local map for export and evidence resolution
            for chunk in chunks:
                project.chunks[chunk.chunk_id] = chunk
            report.ingested_files.append(source.path)

            citation_key = project.bib_builder.add_entry(
                BibEntry(
                    key="",
                    title=source.title,
                    authors=source.authors,
                    year=source.year,
                    source_path=source.path,
                )
            )
            project.source_to_citation[source.source_id] = citation_key

        report.total_sources = len(project.sources)
        report.total_chunks = len(project.chunks)
        return report

    def build_outline(self, topic: str, project_id: str, constraints: dict | None = None) -> OutlinePlan:
        project = self.get_project(project_id)
        project.topic = topic.strip()
        constraints = constraints or {}
        if "paragraphs_per_section" not in constraints:
            constraints["paragraphs_per_section"] = int(self.settings["writer"]["default_paragraphs_per_section"])

        outline = self.planner.build_outline(
            topic=project.topic,
            constraints=constraints,
            venue_style=self.settings["citation"]["style"],
        )
        project.outline = outline
        project.section_drafts.clear()
        project.citation_formatter.reset()
        return outline

    def draft_section(
        self,
        section_id: str,
        project_id: str,
        constraints: dict | None = None,
    ) -> list[ParagraphDraft]:
        project = self.get_project(project_id)
        if not project.outline:
            raise ValueError("Outline does not exist. Build an outline first.")

        section = project.outline.get_section(section_id)
        if not section:
            raise KeyError(f"Section not found: {section_id}")

        constraints = constraints or {}
        drafts = self.writer.draft_section(
            project_id=project_id,
            paper_title=project.outline.title,
            section=section,
            constraints=constraints,
        )

        for paragraph in drafts:
            citation_keys: list[str] = []
            for evidence in paragraph.evidence_list:
                citation_key = project.source_to_citation.get(evidence.source_citation_key, evidence.source_citation_key)
                evidence.source_citation_key = citation_key
                citation_keys.append(citation_key)

            in_text = project.citation_formatter.format_in_text(citation_keys)
            if in_text:
                paragraph.citation_markers = [in_text]
                if "INSUFFICIENT_EVIDENCE" not in paragraph.paragraph_text:
                    paragraph.paragraph_text = paragraph.paragraph_text.rstrip()
                    if in_text not in paragraph.paragraph_text:
                        paragraph.paragraph_text = f"{paragraph.paragraph_text} {in_text}"

        project.section_drafts[section_id] = drafts
        return drafts

    def revise_text(self, text: str, mode: str = "conservative") -> RevisedText:
        return self.reviser.revise(text=text, mode=mode)

    def export_project(self, project_id: str) -> ExportArtifacts:
        project = self.get_project(project_id)
        if not project.outline:
            raise ValueError("Outline does not exist.")
        if not project.section_drafts:
            raise ValueError("No section drafts found.")

        ts = datetime.utcnow().strftime("%Y%m%d_%H%M%S")
        output_dir = Path(project.root_dir) / "exports" / ts
        artifacts = export_project_markdown(project=project, output_dir=str(output_dir))
        return artifacts
