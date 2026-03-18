from fastapi import APIRouter
from typing import Union, Optional, List
from pydantic import BaseModel,Field,field_validator
from datetime import date

app03 = APIRouter()

class Addr(BaseModel):
    city:str
    privonce:str
class User(BaseModel):#先转换，失败之后报错
    id: int
    name: str="root"
    age: int=Field(default=0,gt=0,lt=100)#大于0小于100
    brith: Optional[date]=None
    fridens: List[int]=[]
    addr:Addr
    #类型校验
    @field_validator("name")
    @classmethod
    def name_must_alaph(cls,value):
        assert value.isalpha(),'名字必须是字母' #如果正确往下执行，错误输出
        return value


#路由匹配按照从上到下的顺序
@app03.post('/data/')
def data(user: User):
    print(user.dict)
    return user
