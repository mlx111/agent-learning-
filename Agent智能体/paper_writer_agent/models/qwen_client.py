from __future__ import annotations

import logging
import os
from dataclasses import dataclass

logger = logging.getLogger(__name__)


@dataclass
class LLMStatus:
    enabled: bool
    available: bool
    provider: str
    model_name: str
    reason: str = ""


class QwenClient:
    """Thin runtime wrapper for Tongyi Qwen via LangChain ChatTongyi."""

    def __init__(
        self,
        model_name: str = "qwen-plus",
        temperature: float = 0.2,
        enabled: bool = True,
    ):
        self.model_name = model_name
        self.temperature = temperature
        self.enabled = enabled
        self.provider = "tongyi"
        self._model = None

        try:
            from dotenv import load_dotenv  # type: ignore

            load_dotenv()
        except Exception:
            pass

    def _has_api_key(self) -> bool:
        return bool(os.getenv("DASHSCOPE_API_KEY"))

    def _load_chat_model(self):
        if self._model is not None:
            return self._model
        if not self.enabled or not self._has_api_key():
            return None

        try:
            from langchain_community.chat_models import ChatTongyi  # type: ignore
        except Exception:
            try:
                from langchain_community.chat_models.tongyi import ChatTongyi  # type: ignore
            except Exception as exc:
                logger.info("ChatTongyi not available: %s", exc)
                return None

        try:
            self._model = ChatTongyi(model=self.model_name, temperature=self.temperature)
            return self._model
        except Exception as exc:
            logger.info("Failed to init ChatTongyi: %s", exc)
            return None

    def is_available(self) -> bool:
        if not self.enabled:
            return False
        if not self._has_api_key():
            return False
        return self._load_chat_model() is not None

    def status(self) -> LLMStatus:
        if not self.enabled:
            return LLMStatus(
                enabled=False,
                available=False,
                provider=self.provider,
                model_name=self.model_name,
                reason="disabled_by_config",
            )
        if not self._has_api_key():
            return LLMStatus(
                enabled=True,
                available=False,
                provider=self.provider,
                model_name=self.model_name,
                reason="missing_DASHSCOPE_API_KEY",
            )
        available = self._load_chat_model() is not None
        return LLMStatus(
            enabled=True,
            available=available,
            provider=self.provider,
            model_name=self.model_name,
            reason="" if available else "chat_model_unavailable",
        )

    def generate(self, system_prompt: str, user_prompt: str) -> str:
        model = self._load_chat_model()
        if model is None:
            raise RuntimeError("Qwen client is unavailable.")

        try:
            from langchain_core.messages import HumanMessage, SystemMessage  # type: ignore
        except Exception as exc:
            raise RuntimeError("langchain_core is required for message types.") from exc

        response = model.invoke(
            [
                SystemMessage(content=system_prompt),
                HumanMessage(content=user_prompt),
            ]
        )
        content = getattr(response, "content", "")
        if isinstance(content, list):
            content = "".join([str(item) for item in content])
        content = str(content).strip()
        if not content:
            raise RuntimeError("Empty response from Qwen model.")
        return content
