import socket

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind(("localhost", 5000))
server.listen(1)

print("Server waiting...")

client_socket, addr = server.accept()

msg = client_socket.recv(1024).decode()
print("Received:", msg)

client_socket.close()
server.close()