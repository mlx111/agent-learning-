import os.path

from langchain_chroma import Chroma
from Agent智能体.utils.config_hanlder import chroma_config
from Agent智能体.model.factor import embed_model
from langchain_text_splitters import RecursiveCharacterTextSplitter
from Agent智能体.utils.path_tool import get_abs_path
from Agent智能体.utils.file_handler import pdf_loader,txt_loader,listdir_with_allowed_type,get_file_md5
from Agent智能体.utils.logger_hannder import logger
class vector_stroge():
    def __init__(self):
        self.vector_stroge = Chroma(
            persist_directory=chroma_config["persist_directory"],
            collection_name=chroma_config["collection_name"],
            embedding_function=embed_model
        )
        self.spliter = RecursiveCharacterTextSplitter(
            chunk_size=chroma_config["chunk_size"],
            chunk_overlap=chroma_config["chunk_overlap"],
            separators=chroma_config["separators"],
            length_function=len
        )

    def get_rertiever(self):
        return self.vector_stroge.as_retriever(search_kwargs={"k": chroma_config["k"]})

    def load_documents(self):
        def check_md5_hex(md5_for_check: str):
            if not os.path.exists(get_abs_path(chroma_config["md5_hex_store"])):
                open(get_abs_path(chroma_config["md5_hex_store"]), "w", encoding="utf-8").close()
                return False
            with open(get_abs_path(chroma_config["md5_hex_store"]), "r", encoding="utf-8") as f:
                for line in f.readlines():
                    line = line.strip()
                    if line == md5_for_check:
                        return True
                return False
        def save_md5(md5_for_check):
            with open(get_abs_path(chroma_config["md5_hex_store"]), "a", encoding="utf-8") as f:
                f.write(md5_for_check+"\n")

        def get_file_documents(read_path:str):
            if read_path.endswith("txt"):
                return txt_loader(read_path)
            elif read_path.endswith("pdf"):
                return pdf_loader(read_path)
            return []
        allowed_list=listdir_with_allowed_type(get_abs_path(chroma_config["data_path"])
                                               ,tuple(chroma_config["allow_knowledge_file_type"]))
        for path in allowed_list:
            md5_hex=get_file_md5(path)
            if check_md5_hex(md5_hex):
                logger.info(f"[加载知识库]{path}已经存在知识库中")
                continue
            try:
                documents= get_file_documents(path)
                if not documents:
                    logger.warning(f"[加载知识库]{path}没有内容")
                    continue
                split_document=self.spliter.split_documents(documents)

                if not split_document:
                    logger.warning(f"[加载知识库]{path}分片后没有有效内容")
                    continue

                self.vector_stroge.add_documents(split_document)

                save_md5(md5_hex)
                logger.info(f"[加载知识库成功")
            except Exception as e:
                #记录详细的堆栈
                logger.error(f"[加载知识库]{path}失败,{str(e)}",exc_info=True)
