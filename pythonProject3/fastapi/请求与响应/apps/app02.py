from fastapi import APIRouter
from typing import Union,Optional
app02 = APIRouter()

#路由匹配按照从上到下的顺序
@app02.get('/jobs/{kd}',summary="这是一个跟用户接口",description="主要用来登录")

async def get_job(kd,lx:Optional[str]=None):#有默认参数可以填也可以不填  union不同类型 optional[str]=union[str,none]

    print("user_id:","root")
    return {"kd":kd,
            "lx":lx}


