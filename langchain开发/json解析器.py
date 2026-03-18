from langchain_core.output_parsers import StrOutputParser
from langchain_core.output_parsers import JsonOutputParser
from langchain_core.prompts import PromptTemplate
from langchain_community.chat_models.tongyi import ChatTongyi
from dotenv import load_dotenv

load_dotenv()
# 1. 初始化解析器
str_parser = StrOutputParser()
json_parser = JsonOutputParser()

# 2. 初始化模型（使用了 qwen3-max 模型）
model = ChatTongyi(model="qwen3-max")

# 3. 定义第一个提示模板：要求起名并返回 JSON 格式
first_prompt = PromptTemplate.from_template(
    "我邻居姓：{lastname}，刚生了{gender}，请起名，并封装到JSON格式返回给我，"
    "要求key是name，value就是起的名字。请严格遵守格式要求"
)

# 4. 定义第二个提示模板：解析名字的含义
second_prompt = PromptTemplate.from_template(
    "姓名{name}，请帮我解析含义。"
)

# 5. 构建链式操作 (LCEL)
# 步骤：生成起名提示 -> 模型生成JSON -> 解析JSON -> 传入第二个提示 -> 模型解析含义 -> 解析为字符串
chain = first_prompt | model | json_parser | second_prompt | model | str_parser

# 6. 调用链并传入初始参数
#res: str = chain.invoke({"lastname": "张", "gender": "女儿"})
for chunk in chain.stream({"lastname": "张", "gender": "女儿"}):
    print(chunk,end="",flush=True)
# 7. 打印结果及其类型
