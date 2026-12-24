import socket
import threading
import json

parar = threading.Event()

HEADER = 64
PORT = 5050
# pega o ip da maquina
SERVER = socket.gethostbyname(socket.gethostname()) 
ADDR = (SERVER, PORT)
FORMAT = 'utf-8'

DISCONNECT_MESSAGE = "DISCONNECTOU"


server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind(ADDR)
clientes = {}

def enviar_para_todos():
    # chamar sempre com o lock travado
    texto = json.dumps(list(clientes.values())).encode(FORMAT)
    cabecalho = str(len(texto)).encode(FORMAT)
    cabecalho += b' ' * (HEADER - len(cabecalho))
    for c in list(clientes.keys()):
        try:
            c.sendall(cabecalho + texto)
        except OSError:
            pass

def handle_client(conn, addr):

    print(f"[nova Conexao] {addr} connected")

    clientes[conn] = [0, 0]
    
    connectado = True
    while connectado and (not parar.is_set()):
        msg_length = conn.recv(HEADER).decode(FORMAT)
        if msg_length:
            msg_length = int(msg_length)
            msg = conn.recv(msg_length).decode(FORMAT)

            if msg == DISCONNECT_MESSAGE:
                del clientes[conn]
                enviar_para_todos()
                connectado = False
                break
            
            x, y = msg.split(",")
            clientes[conn] = [int(x), int(y)]
            # print(f"{clientes}")
            enviar_para_todos()

    conn.close()


def start():
    server.listen()
    print(f"[listening] Server is listening on {SERVER}")
    server.settimeout(1.0)
    while not parar.is_set():
        try:
            conn, addr = server.accept()
        except socket.timeout:
            continue
        thread = threading.Thread(target=handle_client, args=(conn, addr), daemon=True)
        thread.start()
        print(f"[Conexao ativa] {threading.active_count() - 1}")
        # print(f"{clientes}")