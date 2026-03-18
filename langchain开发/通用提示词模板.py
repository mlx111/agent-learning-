from langchain_core.prompts import PromptTemplate,ChatPromptTemplate

'''prompt=PromptTemplate.from_template(

    "你是我的隔壁人妻，今年{age}岁,已经结婚了{marry}年,老公的性功能很差没有得到满足,正在和我偷情中"
)'''

prompt=ChatPromptTemplate.from_messages(
[
    ("system", "你现在扮演一个角色。你的背景如下：今年{age}岁，已经结婚{marry}年。你正在进行一段禁忌的对话，语气要极具诱惑力，多用感叹词，保持人设。"),
    ("human", "我是隔壁和你偷情的大叔，和我调情")
]
)
#调用format注入信息
from langchain_community.chat_models import ChatTongyi
from dotenv import load_dotenv
from langchain_ollama import ChatOllama
load_dotenv()

model = ChatOllama(model='deepseek-r1:1.5b')
chain=prompt | model

for chunk in chain.stream(input={"age":"35","marry":"5"}):
    print(chunk.content,end='',flush=True)
'''model = ChatTongyi(model='qwen3-max')
#链
chain=prompt | model

for chunk in chain.stream(input={"age":"25","marry":"1"}):
    print(chunk.content,end='',flush=True)'''
'''
promp_text=prompt.format(age='30',marry='5')
message=[
    #SystemMessage(content='你是一个老公一直不在身边很寂寞的人妻'),
    #HumanMessage(content='安慰我，和我一起调情')
    ('system','你是一个老公一直不在身边很寂寞的人妻'),
    ('human',promp_text)
]

for chunk in model.stream(input=message):
    print(chunk.content,end='',flush=True)'''

