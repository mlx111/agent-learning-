from fastapi import APIRouter
from pydantic import BaseModel,EmailStr
from typing import Optional,Union,List
from datetime import date
app07=APIRouter()

class userin(BaseModel):
    username:str
    password:str
    #emails:EmailStr
    full_name:Optional[str]=None

class userout(BaseModel):
    username:str
    #emails:EmailStr
    full_name:Optional[str]=None

class Item(BaseModel):
    name: str
    description: Union[str, None] = None
    price: float
    tax: float = 10.5
    tags: List[str] = []


items = {
    "foo": {"name": "Foo", "price": 50.2},
    "bar": {"name": "Bar", "description": "The bartenders", "price": 62, "tax": 20.2},
    "baz": {"name": "Baz", "description": None, "price": 50.2, "tax": 10.5, "tags": []},
}


@app07.post("/userin",response_model=userout)
def get_user(user:userin):
    return user

#只显示设置了的参数
@app07.get("/items/{item_id}", response_model=Item,response_model_exclude_unset=True)
async def read_item(item_id: str):
    return items[item_id]