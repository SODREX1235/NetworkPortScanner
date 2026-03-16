import threading
from network import scan_port

target = input("IP alvo: ")

for port in range(1,1000):

    thread = threading.Thread(
        target=scan_port,
        args=(target, port)
    )

    thread.start()