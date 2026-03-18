import os

from langchain_community.document_loaders import PyPDFLoader, TextLoader
from langchain_core.documents import Document

from logger_hannder import logger
import hashlib

def get_file_md5(file_path:str):
    if not os.path.exists(file_path):
        logger.error(f"[错误]{file_path}不存在")
        return
    if not os.path.isfile(file_path):
        logger.error(f"[错误]{file_path}不存是文件")
        return

    md5_obj=hashlib.md5()
    chunk_szie=4096
    try:
        with open(file_path,"rb") as f:
            while chunk:=f.read(chunk_szie):
                md5_obj.update(chunk)
            md5_hex=md5_obj.hexdigest()

            return md5_hex
    except Exception as e:
        logger.error("[错误]MD5计算失败")
        return None



def listdir_with_allowed_type(path: str, allowed_types: tuple[str]):
    files = []

    if not os.path.is_dir(path):
        logger.error(f"[listdir_with_allowed_type]{path}不是文件夹")
        return allowed_types

    for f in os.listdir(path):
        if f.endswith(allowed_types):
            files.append(os.path.join(path, f))

    return tuple(files)


def pdf_loader(filepath: str, passwd=None) -> list[Document]:
    return PyPDFLoader(filepath, passwd).load()


def txt_loader(filepath: str) -> list[Document]:
    return TextLoader(filepath).load()