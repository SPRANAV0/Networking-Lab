import socket

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind(("localhost", 5000))
server.listen(1)

client_socket, addr = server.accept()

while True:
 msg = client_socket.recv(1024).decode()
 if msg.lower() == "exit":
  break
client_socket.send(msg.encode())

client_socket.close()
server.close()