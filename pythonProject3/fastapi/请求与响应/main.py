from fastapi import  FastAPI
from apps.app01 import app01
from apps.app02 import app02
from apps.app03 import app03
from apps.app04 import app04
from apps.app05 import app05
from apps.app06 import app06
from apps.app07 import app07
#静态文件
from fastapi.staticfiles import StaticFiles
import uvicorn

app=FastAPI()
app.mount("/static",StaticFiles(directory="statics"))

app.include_router(app01,prefix="/user",tags=["01 路径参数"])
app.include_router(app02,prefix="/user",tags=["02 查询参数"])
app.include_router(app03,prefix="/user",tags=["03 请求体"])
app.include_router(app04,prefix="/user",tags=["04 form表单"])
app.include_router(app05,prefix="/user",tags=["05 文件上传"])
app.include_router(app06,prefix="/user",tags=["06 request请求"])
app.include_router(app07,prefix="/user",tags=["07 request_model"])
if __name__=="__main__":
    uvicorn.run("main:app",port=8080,reload=True)