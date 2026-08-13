
import socket

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind(("localhost", 5000))
server.listen(1)

client_socket, addr = server.accept()

sentence = client_socket.recv(1024).decode()
word_count = len(sentence.split())

client_socket.send(f"Total Words = {word_count}".encode())

client_socket.close()
server.close()