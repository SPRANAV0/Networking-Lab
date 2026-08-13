import socket

hostname = socket.gethostname()
print("Hostname:", hostname)

ip = socket.gethostbyname(hostname)
print("Local IP:", ip)

google_ip = socket.gethostbyname("www.google.com")
print("Google IP:", google_ip)