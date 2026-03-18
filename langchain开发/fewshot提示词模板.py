from langchain_core.prompts import FewShotPromptTemplate,PromptTemplate
prompt=PromptTemplate.from_template(
    "单词:{word},反义词:{anymo}"
)

example_data=[
    {'word':"大","anymo":"小"},
    {'word':"上","anymo":"下"},
]

fewshot= FewShotPromptTemplate(
    example_prompt=prompt,
    examples=example_data,
    prefix="告诉我输入单词的反义词，示例如下",
    suffix="基于上面的示例，告诉我{input_word}的反义词",
    input_variables=["input_word"]
)

prompt_text=fewshot.invoke(input={"input_word":"人妻"}).to_string()

from langchain_ollama.llms import OllamaLLM

model = OllamaLLM(model="deepseek-r1:1.5b")

res=model.invoke(input=prompt_text)

print(res)

