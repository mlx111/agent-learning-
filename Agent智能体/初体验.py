from langchain.agents import  create_agent
from langchain_core.tools import tool
from langchain_community.chat_models import ChatTongyi

from dotenv import load_dotenv
load_dotenv()
@tool(description="查询天气")
def get_weather():
    return "晴天"

agent=create_agent(
    model=ChatTongyi(model="qwen3-max"),
    tools=[get_weather],
    system_prompt="你是一个聊天助手，回答用户的问题"
)

res=agent.invoke({
    "messages":[
        {"role":"user","content":"告诉我明天的天气"}
    ]
})

for mess in res["messages"]:
    print(type(mess).__name__,mess.content)