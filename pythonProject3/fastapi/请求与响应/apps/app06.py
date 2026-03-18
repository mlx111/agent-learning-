from  fastapi import APIRouter,Request


app06=APIRouter()

@app06.post("/request")
def request(request:Request):
    print("url:",request.url)
    print("客户端iP地址",request.client.host)
    print("请求头,客户端宿主",request.headers.get("user-agent"))
    print("cookies:",request.cookies)
    return {
        "url":request.url
    }