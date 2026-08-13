import socket

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect(("localhost", 5000))

msg = input("Enter sentence: ")
client.send(msg.encode())

result = client.recv(1024).decode()
print(result)

client.close()