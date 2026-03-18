from fastapi import APIRouter,Form
from typing import Union, Optional, List
from pydantic import BaseModel,Field,field_validator
from datetime import date

app04 = APIRouter()

@app04.post("/regin")
def data (username:str=Form(),password:str=Form()):
    print(f"username:{username},password:{password}")
    #数据库添加
    return {
        "usename":username,
        "password":password
    }
