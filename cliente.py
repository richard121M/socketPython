import socket

HEADER = 64
PORT = 5050
# pega o ip da maquina
FORMAT = 'utf-8'
DISCONNECT_MESSAGE = "DISCONNECTOU"
SERVER = input("digite o ip do sevidor:")

ADDR = (SERVER, PORT)
client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect(ADDR)

def send(msg):
    message = msg.encode(FORMAT)
    msg_length = len(message)
    send_length = str(msg_length).encode(FORMAT)

    send_length += b' ' * (HEADER - len(send_length))

    client.send(send_length)
    client.send(message)

    print(client.recv(2048).decode(FORMAT))

def mensagens():
    rodar = True
    while rodar:
        men = input("->")
        if (men != '0'):
            send(men)
        else:
            send(DISCONNECT_MESSAGE)
            rodar = False

mensagens()
# send("OI galera")