import socket

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind(("localhost", 5000))
server.listen(1)

client_socket, addr = server.accept()

data = client_socket.recv(1024).decode()
num1, op, num2 = data.split()

num1 = float(num1)
num2 = float(num2)

if op == "+":
 result = num1 + num2
elif op == "-":
 result = num1 - num2
elif op == "*":
 result = num1 * num2
elif op == "/":
 result = num1 / num2
else:
 result = "Invalid operation"

client_socket.send(str(result).encode())

client_socket.close()
server.close()