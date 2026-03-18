from __future__ import annotations

import re

from paper_writer_agent.core.state import RevisedText
from paper_writer_agent.models.qwen_client import QwenClient


class ReviserAgent:
    REPLACEMENTS = {
        "can't": "cannot",
        "won't": "will not",
        "don't": "do not",
        "doesn't": "does not",
        "it's": "it is",
        "we're": "we are",
    }

    def __init__(self, llm_client: QwenClient | None = None):
        self.llm_client = llm_client

    def _fallback_revise(self, text: str, mode: str = "conservative") -> RevisedText:
        if mode != "conservative":
            return RevisedText(
                original_text=text,
                revised_text=text,
                mode=mode,
                notes=["Unsupported revision mode. Returned original text."],
            )

        revised = text
        for old, new in self.REPLACEMENTS.items():
            revised = re.sub(rf"\b{re.escape(old)}\b", new, revised, flags=re.IGNORECASE)
        revised = re.sub(r"\s+", " ", revised).strip()
        if revised and revised[-1] not in ".!?":
            revised += "."

        return RevisedText(
            original_text=text,
            revised_text=revised,
            mode=mode,
            notes=[
                "Applied conservative academic rewrite.",
                "Normalized spacing and expanded common contractions.",
            ],
        )

    def _llm_revise(self, text: str, mode: str = "conservative") -> RevisedText | None:
        if mode != "conservative":
            return None
        if not self.llm_client or not self.llm_client.is_available():
            return None

        system_prompt = (
            "You are an academic English reviser. Perform conservative rewriting only, "
            "preserve original meaning and keep existing citation markers like [1]."
        )
        user_prompt = (
            "Revise the paragraph conservatively for grammar, clarity, and academic tone. "
            "Do not add new claims. Output plain text only.\n\n"
            f"Paragraph:\n{text}"
        )
        try:
            revised = self.llm_client.generate(system_prompt=system_prompt, user_prompt=user_prompt).strip()
        except Exception:
            return None
        if not revised:
            return None
        return RevisedText(
            original_text=text,
            revised_text=revised,
            mode=mode,
            notes=["Revised by Qwen with conservative constraints."],
        )

    def revise(self, text: str, mode: str = "conservative") -> RevisedText:
        revised = self._llm_revise(text=text, mode=mode)
        if revised:
            return revised
        return self._fallback_revise(text=text, mode=mode)
