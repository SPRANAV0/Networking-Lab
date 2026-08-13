import socket

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind(("localhost", 5000))
server.listen(1)

client_socket, addr = server.accept()

msg = client_socket.recv(1024).decode()
print("Client:", msg)

client_socket.send("Welcome Client".encode())

client_socket.close()
server.close()