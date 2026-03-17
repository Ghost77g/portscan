import socket

ip = input("Digite o ip/host:")
ports = [21, 22,23, 25, 80, 135, 443, 3306, 8080]

for port in ports:
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(0.1)
    c =sock.connect_ex((ip, int(port)))
    if c == 0:
        print(f"porta {port} aberta")
    else:
        print(f"porta {port} fechada")

print("scan finalizado")
