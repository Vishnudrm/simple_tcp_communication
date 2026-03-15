import socket
HOST="127.0.0.1"
PORT=12345
server=socket.socket(socket.AF_INET,socket.SOCK_STREAM)
server.bind((HOST,PORT))
server.listen(1)

print("server is listening")
conn, addr = server.accept()
print("Connected by", addr)


while True:
    data = conn.recv(1024).decode()

    if not data:
        break

    print("Client:", data)

    message = input("Server: ")
    conn.send(message.encode())

conn.close()