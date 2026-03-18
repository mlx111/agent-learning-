from __future__ import annotations

import json
import re

from paper_writer_agent.core.state import OutlinePlan, SectionSpec
from paper_writer_agent.models.qwen_client import QwenClient


def _slugify(value: str) -> str:
    lowered = value.lower().strip()
    slug = re.sub(r"[^a-z0-9]+", "_", lowered).strip("_")
    return slug or "section"


class PlannerAgent:
    DEFAULT_SECTIONS = [
        ("Introduction", "Define the problem and motivation."),
        ("Related Work", "Contrast prior work and identify gaps."),
        ("Method", "Explain the approach, assumptions, and algorithm."),
        ("Experiments", "Describe setup, metrics, and outcomes."),
        ("Discussion", "Interpret findings, limitations, and implications."),
        ("Conclusion", "Summarize contributions and future work."),
    ]

    def __init__(self, llm_client: QwenClient | None = None):
        self.llm_client = llm_client

    def _fallback_outline(
        self,
        topic: str,
        constraints: dict | None = None,
        venue_style: str = "IEEE",
    ) -> OutlinePlan:
        constraints = constraints or {}
        paragraph_count = int(constraints.get("paragraphs_per_section", 2))
        custom_sections = constraints.get("sections")

        sections: list[SectionSpec] = []
        if custom_sections:
            for section_name in custom_sections:
                sections.append(
                    SectionSpec(
                        section_id=_slugify(section_name),
                        heading=section_name,
                        objective=f"Address the core points for {section_name}.",
                        target_paragraphs=paragraph_count,
                    )
                )
        else:
            for heading, objective in self.DEFAULT_SECTIONS:
                sections.append(
                    SectionSpec(
                        section_id=_slugify(heading),
                        heading=heading,
                        objective=objective,
                        target_paragraphs=paragraph_count,
                    )
                )

        research_question = constraints.get(
            "research_question",
            f"What methods and evidence best address {topic}?",
        )
        title = constraints.get("title", topic.strip() or "Untitled Research Paper")
        return OutlinePlan(
            title=title,
            research_question=research_question,
            sections=sections,
            target_venue_style=venue_style,
        )

    @staticmethod
    def _extract_json(raw: str) -> dict | None:
        text = raw.strip()
        try:
            return json.loads(text)
        except Exception:
            pass
        match = re.search(r"\{.*\}", text, flags=re.DOTALL)
        if not match:
            return None
        try:
            return json.loads(match.group(0))
        except Exception:
            return None

    def _llm_outline(
        self,
        topic: str,
        constraints: dict | None = None,
        venue_style: str = "IEEE",
    ) -> OutlinePlan | None:
        if not self.llm_client or not self.llm_client.is_available():
            return None

        constraints = constraints or {}
        paragraph_count = int(constraints.get("paragraphs_per_section", 2))
        system_prompt = (
            "You are an academic writing planner for English research papers. "
            "Return valid JSON only."
        )
        user_prompt = (
            f"Topic: {topic}\n"
            f"Venue style: {venue_style}\n"
            f"Target paragraphs per section: {paragraph_count}\n"
            "Build a practical paper outline for IEEE-style writing.\n"
            "Return JSON in this exact schema:\n"
            "{"
            '"title": "...",'
            '"research_question": "...",'
            '"sections": [{"heading":"...","objective":"...","target_paragraphs":2}]'
            "}\n"
            "Constraints:\n"
            "- 5 to 8 sections\n"
            "- headings must be concise and in English\n"
            "- objective must be one sentence"
        )
        try:
            raw = self.llm_client.generate(system_prompt=system_prompt, user_prompt=user_prompt)
        except Exception:
            return None
        payload = self._extract_json(raw)
        if not payload or "sections" not in payload:
            return None

        sections: list[SectionSpec] = []
        for item in payload.get("sections", []):
            heading = str(item.get("heading", "")).strip()
            objective = str(item.get("objective", "")).strip()
            target = int(item.get("target_paragraphs", paragraph_count) or paragraph_count)
            if not heading or not objective:
                continue
            sections.append(
                SectionSpec(
                    section_id=_slugify(heading),
                    heading=heading,
                    objective=objective,
                    target_paragraphs=max(target, 1),
                )
            )
        if not sections:
            return None

        title = str(payload.get("title") or constraints.get("title") or topic).strip() or topic
        research_question = str(
            payload.get("research_question")
            or constraints.get("research_question")
            or f"What methods and evidence best address {topic}?"
        ).strip()
        return OutlinePlan(
            title=title,
            research_question=research_question,
            sections=sections,
            target_venue_style=venue_style,
        )

    def build_outline(
        self,
        topic: str,
        constraints: dict | None = None,
        venue_style: str = "IEEE",
    ) -> OutlinePlan:
        outline = self._llm_outline(topic=topic, constraints=constraints, venue_style=venue_style)
        if outline:
            return outline
        return self._fallback_outline(topic=topic, constraints=constraints, venue_style=venue_style)
