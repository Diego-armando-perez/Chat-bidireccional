import socket
import threading

HOST = None
PORT = 5000

def recibir(sock):
    while True:
        try:
            mensaje = sock.recv(1024).decode("utf-8")
            if not mensaje:
                break
            print(f"\n[Servidor]: {mensaje}")
        except:
            break

cliente = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
cliente.connect((HOST, PORT))
print("Conectado al servidor")


hilo = threading.Thread(target=recibir, args=(cliente,))
hilo.start()


while True:
    msg = input("Tú: ")
    cliente.send(msg.encode("utf-8"))