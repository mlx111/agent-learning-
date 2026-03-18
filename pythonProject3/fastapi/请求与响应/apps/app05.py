from fastapi import APIRouter,Form,File,UploadFile
from typing import Union, Optional, List
from pydantic import BaseModel,Field,field_validator
from datetime import date
import os
app05 = APIRouter()


@app05.post("/file/")
def get_file(file:bytes=File()):
    #小文件
    print("file:",len(file))
    return {
        "file":len(file)
    }

@app05.post("/files/")
def get_files(files:List[bytes]=File()):
    #小文件
    print("file:",len(files))
    return {
        "file":len(files)
    }
@app05.post("/uploadfile/")
def get_files(files:UploadFile):
    #小文件
    print("file:",files)
    path=os.path.join("imgs",files.filename)
    with open(path,"wb") as f:
        for line in files.file:
            f.write(line)
    return {
        "file":files.filename
    }