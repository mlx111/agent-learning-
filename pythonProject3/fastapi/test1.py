from datetime import datetime
from typing import Optional,List

from pydantic import BaseModel, PositiveInt


class User(BaseModel):
    id: int
    name: str = 'John Doe'
    signup_ts: Optional[datetime]
    friends: List[int]=[]


external_data = {
    'id': 123,#自动转换类型
    'signup_ts': '2019-06-01 12:22',
    'friends': [1,2,'3']
}

user = User(**external_data)#实例化

print(user.id)
#> 123
print(repr(user.signup_ts))#变量类型

print(user.friends)

print(user.dict)
"""
{
    'id': 123,
    'name': 'John Doe',
    'signup_ts': datetime.datetime(2019, 6, 1, 12, 22),
    'tastes': {'wine': 9, 'cheese': 7, 'cabbage': 1},
}"""
