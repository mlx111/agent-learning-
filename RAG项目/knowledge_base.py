import os
import config_md5 as config
import hashlib

from langchain_chroma import Chroma
from langchain_community.embeddings import DashScopeEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter
from datetime import datetime
from dotenv import load_dotenv

load_dotenv()


def save_md5(md5_str):
    with open(config.md5_path, "w", encoding="utf-8") as f:
        f.write(md5_str + "\n")


def check_md5(md5_str):
    # fasle表示未处理过
    # true表示处理过
    if not os.path.exists(config.md5_path):
        open(config.md5_path, "w", encoding="utf-8").close()
        return False
    else:
        for line in open(config.md5_path, "r", encoding="utf-8").readlines():
            line = line.strip()  # 处理空格和回车
            if line == md5_str:
                return True
        return False


def get_string_md5(input_str: str, encoding="utf-8"):
    str_byte = input_str.encode(encoding=encoding)
    md5_obj = hashlib.md5()
    md5_obj.update(str_byte)
    md5_hex = md5_obj.hexdigest()  #16进制字符串
    return md5_hex


class KnowledgeBaseService():
    def __init__(self):
        #如果不存在则创建
        os.makedirs(config.persist_directory, exist_ok=True)
        self.chroma = Chroma(
            collection_name=config.collection_name,
            embedding_function=DashScopeEmbeddings(model="text-embedding-v4"),
            persist_directory=config.persist_directory
        )
        self.spliter = RecursiveCharacterTextSplitter(
            chunk_size=config.chunk_size,  #文本最大长度
            chunk_overlap=config.chunk_overlap,  #字符重叠的字数
            separators=config.separators,
            length_function=len
        )

    def upload_by_str(self, data: str, filename):
        md5_str = get_string_md5(data)

        if check_md5(md5_str):
            return "[跳过]内容已存在"
        if len(data) > config.max_split_number:
            know_chunk = self.spliter.split_text(data)
        else:
            know_chunk = [data]
        metadata = {
            "source": filename,
            "create_time": datetime.now().strftime("%Y-%m-%d %H:%M:%S "),
            "opertor": "马兰萱"
        }
        self.chroma.add_texts(  #加载到向量数据库中
            know_chunk,
            metadatas=[metadata for _ in know_chunk]
        )
        save_md5(md5_str)

        return "[成功]内存已存储"


if __name__ == '__main__':
    service = KnowledgeBaseService()
    r = service.upload_by_str("马兰萱", "textfile")
    print(r)
