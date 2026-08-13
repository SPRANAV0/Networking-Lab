import socket

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect(("localhost", 5000))

msg = input("Enter message: ")
client.send(msg.encode())

client.close()