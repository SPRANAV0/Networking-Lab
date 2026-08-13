import socket

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect(("localhost", 5000))

while True:
 msg = input("Enter message: ")
 client.send(msg.encode())

 if msg.lower() == "exit":
    break

reply = client.recv(1024).decode()
print("Echo:", reply)

client.close()