from langchain_community.document_loaders import JSONLoader

'''
loader= JSONLoader(
    file_path="./csv_data/stu.json",
    jq_schema=".",
    text_content=False #抽取的不是字符串
)'''
'''loader= JSONLoader(
    file_path="./csv_data/stus.json",
    jq_schema=".[].name",
    text_content=False #抽取的不是字符串
)'''
loader= JSONLoader(
    file_path="csv_data/stus_lines.json",
    jq_schema=".name",
    text_content=False, #抽取的不是字符串
    json_lines=True #每一行都是一个json
)

document=loader.load()

print(document)