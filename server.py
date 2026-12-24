import socket
import threading
import json
import tkinter as tk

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
            print(f"{clientes}")
            enviar_para_todos()

    conn.close()



def ao_fechar(janela):
    print("Janela fechada pelo usuário!")
    parar.set()     
    server.close()
    janela.destroy()  # Encerra a janela de fato


def tela():
    janela = tk.Tk()
    janela.title("Sevidor")
    janela.geometry("200x400")
    texto = tk.Label(
        janela,
        text=f"porta: {SERVER}",
        font=("Arial", 12),
        fg="#1f2937",
    )
    texto02 = tk.Label(
        janela,
        text="Olá, mundo!",
        font=("Arial", 12),
        fg="#1f2937",
    )

    janela.protocol("WM_DELETE_WINDOW",  lambda: ao_fechar(janela))

    texto.pack(expand=True)
    texto02.pack(expand=True)

    janela.mainloop()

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
        print(f"{clientes}")

print("iniciando o Sevidor. . .")
threading.Thread(target=start, daemon=True).start()
tela()