import socket


domain = "www.amazon.com"

ip_address = socket.gethostbyname(domain)

print(f"The IP address of {domain} is {ip_address}")
