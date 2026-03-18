from fastapi import FastAPI
import  uvicorn

from apps.app01.util import shop
from apps.app02.util import user
#实例化
app = FastAPI()

app.include_router(shop,prefix="/shop",tags=["购物中心接口"])
app.include_router(user,prefix="/user",tags=["用户接口"])

if __name__=="__main__":
    uvicorn.run("main:app",port=8080,reload=True)