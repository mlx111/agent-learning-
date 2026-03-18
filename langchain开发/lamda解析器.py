from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableLambda
from langchain_core.prompts import PromptTemplate
from langchain_community.chat_models.tongyi import ChatTongyi
from dotenv import load_dotenv

load_dotenv()
# 初始化解析器
str_parser = StrOutputParser()

# 定义自定义处理函数：将模型输出的内容包装成字典 {"name": 内容}
my_func = RunnableLambda(lambda ai_msg: {"name": ai_msg.content})

# 初始化模型
model = ChatTongyi(model="qwen3-max")

# 第一个模板：仅要求告知名字
first_prompt = PromptTemplate.from_template(
    "我邻居姓：{lastname}，刚生了{gender}，请起名，仅告知我名字，不要额外信息"
)

# 第二个模板：解析名字含义
second_prompt = PromptTemplate.from_template(
    "姓名{name}，请帮我解析含义。"
)

# 构建链：通过 my_func (RunnableLambda) 桥接
chain = first_prompt | model | my_func | second_prompt | model | str_parser
for chunk in chain.stream({"lastname":"马","gender":"男孩"}):
    print(chunk,end='',flush=True)
'''
res: str = chain.invoke({"lastname": "张", "gender": "女儿"})

print(res)
print(type(res))'''