
from vector_stroge import vector_stroge
from Agent智能体.utils.prompt_handler import load_rag_prompts
from langchain_core.prompts import PromptTemplate
from Agent智能体.model.factor import chat_model
from langchain_core.output_parsers import StrOutputParser
class RagSummaryService():
    def __init__(self):
        self.vector_stroge=vector_stroge()
        self.revtriever=self.vector_stroge.get_rertiever()
        self.prompt_text=load_rag_prompts()
        self.prompt_template=PromptTemplate.format_prompt(self.prompt_text)
        self.model=chat_model
        self.chain=self.init_chain()

    def init_chain(self):
        chain=self.prompt_template|self.model|StrOutputParser()
        return chain

    def retriever_docs(self,query):
        return self.revtriever.invoke(query)
    def rag_summary(self,query):
        context_docs=self.retriever_docs(query)

        context=""
        counter=0
        for doc in context_docs:
            counter+=1
            context+=f"[参考资料{counter}],参考资料内容{doc.page_content},元数据{doc.metadata}"


        return self.chain.invoke({
            "input":query,
            "context":context
        })