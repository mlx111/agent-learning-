from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate
from langchain_community.chat_models.tongyi import ChatTongyi

from dotenv import load_dotenv

load_dotenv()

model = ChatTongyi(model="qwen3-max")

parser=StrOutputParser()

prompt=PromptTemplate.from_template(
    "我邻居姓{name},生的孩子的性别是{gender},请为他的孩子取名字"
)

chain=prompt|model|parser|model|parser

res=chain.invoke({"name":"马","gender":"男"})

print(res)
