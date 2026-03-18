import os, json
from typing import Sequence, List

from langchain_community.chat_models import ChatTongyi
from langchain_core.chat_history import BaseChatMessageHistory, InMemoryChatMessageHistory
from langchain_core.messages import BaseMessage, message_to_dict, messages_from_dict
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.runnables import RunnableWithMessageHistory


class FileChatMessageHistory(BaseChatMessageHistory):
    def __init__(self, session_id, storage_path):
        self.session_id = session_id
        self.storage_path = storage_path

        self.file_path = os.path.join(self.storage_path, self.session_id)
        os.makedirs(os.path.dirname(self.file_path), exist_ok=True)

    def add_messages(self, messages: Sequence[BaseMessage]) -> None:
        all_messages = list(self.messages)
        all_messages.extend(messages)  #融合成新的list

        new_message = [message_to_dict(message) for message in all_messages]

        with open(self.file_path, "w", encoding="utf-8") as f:
            json.dump(new_message, f)

    @property
    def messages(self) -> List[BaseMessage]:
        try:
            with open(self.file_path, "r", encoding="utf-8") as f:
                message_data = json.load(f)
                return messages_from_dict(message_data)
        except FileNotFoundError:
            return []

    def clear(self) -> None:
        with open(self.file_path, "w", encoding="utf-8") as f:
            json.dump([], f)


from dotenv import load_dotenv

load_dotenv()

model = ChatTongyi(model="qwen3-max")

'''prompt = PromptTemplate.from_template(
    "你要根据历史记录来回答用户的问题,历史记录：{chat_history},用户提问:{input},请回答"
)
'''
prompt = ChatPromptTemplate.from_messages(
    [
        ("system", "你要根据历史记录来回答用户的问题,对话记录:"),
        MessagesPlaceholder("chat_history"),
        ("human", "请回答下面的问题:{input}")
    ]
)

str_parser = StrOutputParser()

basechain = prompt | model | str_parser


#通过会话id获取历史记录
def get_history(session_id):
    return FileChatMessageHistory(session_id, "chat_history")


conver_chain = RunnableWithMessageHistory(basechain,  #被增强的原有链
                                          get_history,  #通过会话id获取InMemoryChatMessageHistory类
                                          input_messages_key="input",  #用户在输入模板中的占位符
                                          history_messages_key="chat_history"  #用户在输入模板中 的占位符
                                          )

if __name__ == '__main__':
    session_config = {
        "configurable": {
            "session_id": "user_001"
        }
    }

    res = conver_chain.invoke({"input": "东边有一个狗"}, session_config)
    print(res)

    res = conver_chain.invoke({"input": "西边有两个猫"}, session_config)
    print(res)

    res = conver_chain.invoke({"input": "一共有多少宠物"}, session_config)
    print(res)
