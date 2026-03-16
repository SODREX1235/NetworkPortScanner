import socket
from utils import services

def scan_port(ip, port):

    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client.settimeout(1)

    result = client.connect_ex((ip, port))

    if result == 0:

        service = services.get(port, "Desconhecido")

        print(f"Porta {port} aberta - {service}")

    client.close()