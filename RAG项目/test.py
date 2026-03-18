import requests

url = "https://dashscope.aliyuncs.com/compatible-mode/v1/chat/completions"

headers = {
    "Authorization": "Bearer sk-962ab7f25c8c4cd5a5645acb17a6c652",
    "Content-Type": "application/json"
}

data = {
    "model": "qwen-plus",
    "messages": [{"role": "user", "content": "测试一下"}]
}

response = requests.post(url, headers=headers, json=data)
print(response.status_code)
print(response.text)