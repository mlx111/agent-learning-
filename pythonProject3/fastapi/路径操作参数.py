from fastapi import FastAPI
import  uvicorn
#实例化
app = FastAPI()
#get表示查询,影响文档
@app.post("/items",tags=["这是一个items测试接口"],summary="这是一个Itesm summary",description="这是描述",response_description="反应的描述"
          )
#可异步
async def home():
    #默认转为Json
    return {"item":"人妻"}

if __name__=="__main__":
    uvicorn.run("路径操作参数:app",port=8080,reload=True)