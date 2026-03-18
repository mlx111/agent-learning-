from langchain_core.documents import Document
from langchain_core.output_parsers import StrOutputParser
from knowledge_base import KnowledgeBaseService
from langchain_community.embeddings import DashScopeEmbeddings
from vector_stroge import VectorStrogeService
from langchain_community.chat_models import ChatTongyi
from history_file import get_history
from langchain_core.prompts import ChatPromptTemplate,MessagesPlaceholder
from dotenv import load_dotenv
import config_md5 as config
from langchain_core.runnables import RunnablePassthrough, RunnableWithMessageHistory,RunnableLambda

load_dotenv()


class RagService():
    def __init__(self):
        self.vector_service = VectorStrogeService(
            DashScopeEmbeddings(model=config.embodeding_model_name)
        )

        self.prompt_template = ChatPromptTemplate.from_messages(
            [
                (
                    "system", "以我提供的参考资料为主，"
                              "简介专业的回答用户的问题，参考资料{context}"
                ),
                ("system","我提供历史记录如下:"),
                MessagesPlaceholder("history"),
                ("user", "请回答用户提问{input}")
            ]
        )

        self.chat_model = ChatTongyi(model=config.chat_model_name)

        self.chain = self.__getchain__()

    def __getchain__(self):
        retriever = self.vector_service.get_retriever()

        def format_document(docs: list[Document]):
            if not docs:
                return "无相关参考资料"
            format_str = "["
            for doc in docs:
                format_str += f"文档片段：{doc.page_content}\n 文档元数据{doc.metadata}"
            format_str += ']'
            return format_str
        def format_retriever(value:dict):
            return value["input"]
        def format_prompt(value:dict):
            new_value={}
            new_value["input"]=value["input"]["input"]
            new_value["history"]=value["input"]["history"]
            new_value["context"]=value["context"]
            return new_value
        def printprompt(prompt):
            print("="*20)
            print(prompt.to_string())
            print("=" * 20)
            return prompt
        chain = (
                {
                    "input": RunnablePassthrough(), "context": RunnableLambda(format_retriever)|retriever | format_document
                } |RunnableLambda(format_prompt)| self.prompt_template|printprompt | self.chat_model | StrOutputParser()
        )

        conver_chain=RunnableWithMessageHistory(
            chain,
            get_history,
            input_messages_key="input",
            history_messages_key="history",
        )
        return conver_chain


if __name__ == '__main__':
    session_config = {
        "configurable": {
            "session_id": "user_001"
        }
    }
    res=RagService().chain.invoke({"input":"告诉我知识库中有哪些内容"},session_config)
    print(res)