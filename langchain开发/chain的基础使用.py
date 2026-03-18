from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_community.chat_models.tongyi import ChatTongyi
from dotenv import load_dotenv

load_dotenv()
# 1. 定义对话模板
# 包含系统角色设定、历史对话占位符以及当前用户的请求
chat_prompt_template = ChatPromptTemplate.from_messages(
    [
        ("system", "你是一个边塞诗人，可以作诗。"),
        MessagesPlaceholder("history"),
        ("human", "请再来一首唐诗"),
    ]
)

# 2. 模拟历史对话数据
# 这里的对话展示了用户之前的请求和 AI 生成的诗句（《静夜思》和《悯农》）
history_data = [
    ("human", "你来写一个唐诗"),
    ("ai", "床前明月光，疑是地上霜。举头望明月，低头思故乡"),
    ("human", "好诗再来一个"),
    ("ai", "锄禾日当午，汗滴禾下土。谁知盘中餐，粒粒皆辛苦"),
]

# 3. 将历史数据注入模板，生成最终的 prompt 对象
prompt_value = chat_prompt_template.invoke({"history": history_data})

# 打印结果查看
model = ChatTongyi(model="qwen3-max")

chain = chat_prompt_template | model

res = chain.invoke({"history": history_data})

#print(res.content)

for chunk in chain.stream({"history":history_data}):
    print(chunk.content,end="",flush=True)