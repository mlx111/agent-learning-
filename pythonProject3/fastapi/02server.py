#遵循http协议
import socket

sock = socket.socket()

sock.bind(("127.0.0.1", 8080))

sock.listen(5)

while 1:
    conn, addr = sock.accept()  #等待客户端连接 套接字与远程地址
    data=conn.recv(1024) #接收1k数据
    print("客户端的响应信息:\n",data)
    conn.send(b"HTTP/1.1 200 ok\r\nserver:mlx\r\n\r\nhello world")#需要满足响应格式

    conn.close()