import socket
import threading

HOST = "0.0.0.0"
PORT = 5000

def recibir(cliente):
    while True:
        try:
            mensaje = cliente.recv(1024).decode("utf-8")
            if not mensaje:
                break
            print(f"\n[Cliente]: {mensaje}")
        except:
            break

servidor = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
servidor.bind((HOST, PORT))
servidor.listen()

print("Esperando conexión...")
cliente, addr = servidor.accept()
print("Conectado con:", addr)


hilo = threading.Thread(target=recibir, args=(cliente,))
hilo.start()


while True:
    msg = input("Tú: ")
    cliente.send(msg.encode("utf-8"))