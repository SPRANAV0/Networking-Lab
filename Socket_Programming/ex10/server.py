import socket

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind(("localhost", 5000))
server.listen(5)

print("Server running...")

while True:
 client_socket, addr = server.accept()
 print("Connected:", addr)

 msg = client_socket.recv(1024).decode()
 print("Message:", msg)

 client_socket.close()