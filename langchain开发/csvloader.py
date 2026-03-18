from langchain_community.document_loaders import CSVLoader

loader=CSVLoader(
    file_path="csv_data/001.csv",
    csv_args={
        "delimiter":",", #指定分隔符
        "quotechar":'"' , #指定带有分隔符的引号是单引号还是双引号
        #如果有表头不要夹下面
        #"filednames":[]
    },
    encoding="utf-8"
)

for document in loader.lazy_load():
    print(document)