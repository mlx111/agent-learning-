from fastapi import FastAPI
import  uvicorn
#实例化
app = FastAPI()
#get表示查询
@app.get("/")
#可异步
async def home():
    #默认转为Json
    return {"id":1002}

if __name__=="__main__":
    uvicorn.run("quickstart:app",port=8080,reload=True)