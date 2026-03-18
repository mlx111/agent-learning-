from fastapi import APIRouter

app01 = APIRouter()

#路由匹配按照从上到下的顺序
@app01.get('/user/1',summary="这是一个跟用户接口",description="主要用来登录")

async def user_id():

    print("user_id:","root")
    return {"user":"root"}



@app01.get('/user/{user_id}',summary="这是一个登录接口",description="主要用来登录")
#加入Int后无法传输字符串
async def user_id(user_id:int):

    print("user_id:",user_id)
    return {"user":user_id}
