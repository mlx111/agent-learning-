from fastapi import  FastAPI,Request
import uvicorn
from fastapi.templating import Jinja2Templates
from tortoise.contrib.fastapi import register_tortoise
from srtting import TORTOISE_ORM
from api.student import api_student


templates=Jinja2Templates(directory="templates")
app=FastAPI()
app.include_router(api_student,prefix="/student",tags=["学生操作"])
register_tortoise(
    app=app,
    config=TORTOISE_ORM
)

if __name__=="__main__":
    uvicorn.run("main:app",port=8080,reload=True)