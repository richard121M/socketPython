import socket
import threading

HEADER = 64
PORT = 5050
# pega o ip da maquina
SERVER = socket.gethostbyname(socket.gethostname()) 
ADDR = (SERVER, PORT)
FORMAT = 'utf-8'

DISCONNECT_MESSAGE = "DISCONNECTOU"

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind(ADDR)

ListaPosi = []

def handle_client(conn, addr):
    global ListaPosi

    print(f"[nova Conexao] {addr} connected")
    
    id = len(ListaPosi)
    ListaPosi.append([0,0])
    
    connectado = True
    while connectado:
        msg_length = conn.recv(HEADER).decode(FORMAT)
        if msg_length:
            msg_length = int(msg_length)
            msg = conn.recv(msg_length).decode(FORMAT)

            if msg == DISCONNECT_MESSAGE:
                connectado = False
                break

            
            splitMsg = msg.split(",")
            ListaPosi[id] = [int(splitMsg[0]),int(splitMsg[1])]
            print(f"{ListaPosi}")
            conn.send(f"{ListaPosi}".encode(FORMAT))

    conn.close()

def start():
    server.listen()
    print(f"[listening] Server is listening on {SERVER}")
    while True:
        conn, addr = server.accept()
        thread = threading.Thread(target=handle_client, args=(conn, addr))
        thread.start()
        print(f"[Conexao ativa] {threading.active_count() - 1}")

print("iniciando o Sevidor. . .")
start()