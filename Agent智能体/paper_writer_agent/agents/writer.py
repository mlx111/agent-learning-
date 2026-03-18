from __future__ import annotations

import re

from paper_writer_agent.core.state import Evidence, ParagraphDraft, SectionSpec
from paper_writer_agent.models.qwen_client import QwenClient
from paper_writer_agent.retrieval.retriever import EvidenceRetriever


def _clip_sentence(text: str, limit: int = 180) -> str:
    clean = " ".join(text.split())
    if len(clean) <= limit:
        return clean
    return clean[: limit - 3].rstrip() + "..."


def _first_sentence(text: str) -> str:
    parts = re.split(r"(?<=[.!?])\s+", text.strip())
    return parts[0] if parts and parts[0] else text.strip()


class WriterAgent:
    def __init__(
        self,
        retriever: EvidenceRetriever,
        min_evidence_per_paragraph: int = 1,
        max_evidence_per_paragraph: int = 3,
        llm_client: QwenClient | None = None,
    ):
        self.retriever = retriever
        self.min_evidence_per_paragraph = min_evidence_per_paragraph
        self.max_evidence_per_paragraph = max_evidence_per_paragraph
        self.llm_client = llm_client

    def _fallback_paragraph(self, section: SectionSpec, idx: int, paper_title: str, support_lines: list[str]) -> str:
        lead = (
            f"{section.heading} paragraph {idx + 1} synthesizes evidence for "
            f"the question of {paper_title}."
        )
        return f"{lead} Key findings include: " + "; ".join(support_lines) + "."

    def _llm_paragraph(
        self,
        section: SectionSpec,
        idx: int,
        paper_title: str,
        evidence_list: list[Evidence],
    ) -> str | None:
        if not self.llm_client or not self.llm_client.is_available():
            return None

        evidence_block = []
        for num, evidence in enumerate(evidence_list, start=1):
            evidence_block.append(f"E{num}: {evidence.quote}")
        joined = "\n".join(evidence_block)

        system_prompt = (
            "You are an academic writing assistant for English IEEE-style papers. "
            "Write one coherent paragraph using only given evidence."
        )
        user_prompt = (
            f"Paper title: {paper_title}\n"
            f"Section: {section.heading}\n"
            f"Section objective: {section.objective}\n"
            f"Paragraph index: {idx + 1}\n"
            "Requirements:\n"
            "- 110 to 170 words\n"
            "- Formal academic tone\n"
            "- Do not fabricate facts not present in evidence\n"
            "- Preserve conservative claims\n"
            "- Output plain paragraph text only\n\n"
            f"Evidence:\n{joined}"
        )
        try:
            text = self.llm_client.generate(system_prompt=system_prompt, user_prompt=user_prompt).strip()
            return text or None
        except Exception:
            return None

    def draft_section(
        self,
        project_id: str,
        paper_title: str,
        section: SectionSpec,
        constraints: dict | None = None,
    ) -> list[ParagraphDraft]:
        constraints = constraints or {}
        paragraph_count = int(constraints.get("paragraphs_per_section", section.target_paragraphs))
        drafts: list[ParagraphDraft] = []

        for idx in range(paragraph_count):
            query = (
                f"{paper_title} {section.heading} {section.objective} "
                f"paragraph {idx + 1} supporting evidence"
            )
            hits = self.retriever.retrieve(query=query, project_id=project_id)
            chosen_hits = hits[: self.max_evidence_per_paragraph]

            if len(chosen_hits) < self.min_evidence_per_paragraph:
                drafts.append(
                    ParagraphDraft(
                        section_id=section.section_id,
                        paragraph_text=(
                            "INSUFFICIENT_EVIDENCE: Not enough local sources were retrieved for this paragraph. "
                            "Upload more relevant documents and regenerate."
                        ),
                        evidence_list=[],
                        citation_markers=[],
                    )
                )
                continue

            evidence_list: list[Evidence] = []
            support_lines: list[str] = []
            for hit in chosen_hits:
                quote = _clip_sentence(_first_sentence(hit.chunk.text))
                evidence_list.append(
                    Evidence(
                        chunk_id=hit.chunk.chunk_id,
                        quote=quote,
                        reason=f"Supports the objective: {section.objective}",
                        confidence=min(max(hit.score, 0.0), 1.0),
                        source_citation_key=hit.chunk.source_id,
                    )
                )
                support_lines.append(quote)

            paragraph_text = self._llm_paragraph(
                section=section,
                idx=idx,
                paper_title=paper_title,
                evidence_list=evidence_list,
            )
            if not paragraph_text:
                paragraph_text = self._fallback_paragraph(
                    section=section,
                    idx=idx,
                    paper_title=paper_title,
                    support_lines=support_lines,
                )

            drafts.append(
                ParagraphDraft(
                    section_id=section.section_id,
                    paragraph_text=paragraph_text,
                    evidence_list=evidence_list,
                    citation_markers=[],
                )
            )
        return drafts
