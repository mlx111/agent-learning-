from langchain_community.document_loaders import TextLoader

from langchain_text_splitters import RecursiveCharacterTextSplitter

# pip install langchain_text_splitters

loader = TextLoader(file_path="./data/Python基础语法.txt", encoding="utf-8")

docs = loader.load()     # [Document]

spilter=RecursiveCharacterTextSplitter(
    chunk_size=500,          # 分段的最大字符数
    chunk_overlap=50,       # 分段之间允许重叠字符数
    # 文本自然段落分隔的依据符号
    separators=["\n\n", "\n", "。", "！", "？", ".", "!", "?", " ", ""],
)

split_docs=spilter.split_documents(docs)


for doc in split_docs:
    print("="*20)
    print(doc)
    print("="*20)

    