import socket

s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
print("Socket created successfully")
print("Socket info:", s)
s.close()
print("Socket closed")