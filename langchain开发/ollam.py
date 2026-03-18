from langchain_ollama import OllamaLLM

model=OllamaLLM(model='deepseek-r1:1.5b')

#res=model.invoke(input="你是谁，你能做什么")

#print(res)
#流式输出
res=model.stream(input="你是一个大姐姐")

for chunk in res:
    print(chunk,end='',flush=True)