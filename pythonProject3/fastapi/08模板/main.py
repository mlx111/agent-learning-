from fastapi import  FastAPI,Request
import uvicorn
from fastapi.templating import Jinja2Templates

templates=Jinja2Templates(directory="templates")
app=FastAPI()

person=["里伽子","卡特蕾亚","奈绪子","海己"]
age=12
@app.get("/index")
def index(request:Request):
    name="root"
    return templates.TemplateResponse(
        "index.html",  #模板文件
        {
            "request":request,#必须要有
            "age":age,
            "user":name,
            "persons":person
        }   #上下文对象，一个字典
    )

if __name__=="__main__":
    uvicorn.run("main:app",port=8080,reload=True)