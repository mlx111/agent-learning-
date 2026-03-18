from langchain_core.vectorstores import InMemoryVectorStore
from langchain_chroma import Chroma
from langchain_community.embeddings import DashScopeEmbeddings
from langchain_community.document_loaders import CSVLoader
from dotenv import load_dotenv

load_dotenv()

vector_store=Chroma(
    collection_name="test",  #表明
    embedding_function=DashScopeEmbeddings(),  #嵌入式模型
    persist_directory="./chroma_db" #存储的文件夹
)

loader = CSVLoader(
    file_path="csv_data/info.csv",
    encoding="utf-8",
    source_column="source"
)

documents=loader.load()
#添加
vector_store.add_documents(
    documents=documents,   #被添加的文档
    ids=["id"+str(i) for i in range(1,len(documents)+1)]
)

#删除

vector_store.delete(["id1"])

res=vector_store.similarity_search(
    "python简不简单",
    3,
    #filter={"source":"黑马教育"}   #进行过滤
)

print(res)