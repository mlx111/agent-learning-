from langchain_community.chat_models import ChatTongyi

from langchain_core.prompts import PromptTemplate,ChatPromptTemplate,MessagesPlaceholder

from langchain_core.output_parsers import StrOutputParser
#附加历史消息
from langchain_core.runnables.history import RunnableWithMessageHistory

from langchain_core.chat_history import InMemoryChatMessageHistory
from dotenv import load_dotenv

load_dotenv()


model = ChatTongyi(model="qwen3-max")

'''prompt = PromptTemplate.from_template(
    "你要根据历史记录来回答用户的问题,历史记录：{chat_history},用户提问:{input},请回答"
)
'''
prompt=ChatPromptTemplate.from_messages(
    [
        ("system","你要根据历史记录来回答用户的问题,对话记录:"),
        MessagesPlaceholder("chat_history"),
        ("human","请回答下面的问题:{input}")
    ]
)

str_parser = StrOutputParser()

basechain = prompt | model | str_parser

store={}
#通过会话id获取历史记录
def get_history(session_id):
    if session_id not in store:
        store[session_id]=InMemoryChatMessageHistory()
    return store[session_id]

conver_chain = RunnableWithMessageHistory(basechain,  #被增强的原有链
                                          get_history,  #通过会话id获取InMemoryChatMessageHistory类
                                          input_messages_key="input",  #用户在输入模板中的占位符
                                          history_messages_key="chat_history"  #用户在输入模板中 的占位符
                                          )

if __name__ == '__main__':
    session_config={
        "configurable":{
            "session_id":"user_001"
        }
    }

    res=conver_chain.invoke({"input":"东边有一个狗"},session_config)
    print(res)

    res = conver_chain.invoke({"input": "西边有两个猫"}, session_config)
    print(res)

    res = conver_chain.invoke({"input": "一共有多少宠物"}, session_config)
    print(res)