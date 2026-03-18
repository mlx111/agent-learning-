from langchain_community.document_loaders import PyPDFLoader

loader = PyPDFLoader(
    file_path="csv_data/3670414-vor.pdf",
    
    #password=""
)
i=0
for doc in loader.lazy_load():
    i+=1
    print(doc)
    print("="*20,i)
