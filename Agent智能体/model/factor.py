from abc import ABC, abstractmethod

from typing import Optional

from langchain_core.embeddings import Embeddings
from langchain_community.chat_models.tongyi import BaseChatModel, ChatTongyi
from Agent智能体.utils.config_hanlder import rag_config
from Agent智能体.utils import path_tool
from Agent智能体.utils import logger_hannder


class BaseModelFactory(ABC):
    @abstractmethod
    def generator(self) -> Optional[Embeddings | BaseChatModel]:
        pass


class ChatModelFactory(BaseModelFactory):
    def generator(self) -> Optional[Embeddings | BaseChatModel]:
        return ChatTongyi(model=rag_config["chat_model_name"])


class EmbeddingModelFactory(BaseModelFactory):
    def generator(self) -> Optional[Embeddings | BaseChatModel]:
        return ChatTongyi(model=rag_config["embedding_model_name"])


chat_model = ChatModelFactory().generator()

embed_model = EmbeddingModelFactory().generator()
