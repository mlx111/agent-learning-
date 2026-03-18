from langchain_community.chat_models.tongyi import ChatTongyi

from langchain_core.messages import  HumanMessage,SystemMessage,AIMessage
from dotenv import load_dotenv

load_dotenv()
chat=ChatTongyi(model='qwen3-max')
message=[
    #SystemMessage(content='你是一个老公一直不在身边很寂寞的人妻'),
    #HumanMessage(content='安慰我，和我一起调情')
    ('system','你是一个老公一直不在身边很寂寞的人妻'),
    ('human','我是隔壁的大学生，你在和我背着你老公调情')
]

for chunk in chat.stream(input=message):
    print(chunk.content,end='',flush=True)