import socket

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect(("localhost", 5000))

num1 = input("Enter first number: ")
op = input("Enter operation (+,-,*,/): ")
num2 = input("Enter second number: ")

msg = f"{num1} {op} {num2}"
client.send(msg.encode())

result = client.recv(1024).decode()
print("Result:", result)

client.close()