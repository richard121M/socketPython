import socket
import threading
import pygame

HEADER = 64
PORT = 5050
# pega o ip da maquina
FORMAT = 'utf-8'
DISCONNECT_MESSAGE = "DISCONNECTOU"

SERVER = input("digite o ip do sevidor:")
ADDR = (SERVER, PORT)
client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect(ADDR)

playPosi = [0,0]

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
        anti = playPosi
        if (playPosi != [-10,-10]):
            if (playPosi != anti):
                send(f"{playPosi[0]}, {playPosi[1]}")
                anti = playPosi
        else:
            send(DISCONNECT_MESSAGE)
            rodar = False

def Game():
    LARGURA, ALTURA = 400, 300
    FPS = 60

    pygame.init()
    tela = pygame.display.set_mode((LARGURA, ALTURA), pygame.RESIZABLE)
    pygame.display.set_caption("Tela simples")
    relogio = pygame.time.Clock()

    player = pygame.Vector2(0,0)

    rect = pygame.Rect(0, 0, 10, 10)

    rect.x = LARGURA//2
    rect.y = ALTURA//2

    rodando = True
    while rodando:
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                rodando = False
                playPosi = [-10,-10]
                break

        cor_ativa = pygame.Color("dodgerblue2")
        teclas = pygame.key.get_pressed()
        rect.move_ip(teclas[pygame.K_d] - teclas[pygame.K_a],teclas[pygame.K_s] - teclas[pygame.K_w])
        playPosi = [rect.x,rect.y]

        tela.fill((30, 30, 30))  # Cor de fundo em RGB
        pygame.draw.rect(tela, cor_ativa, rect, 2)
        pygame.display.flip()
        relogio.tick(FPS)
    pygame.quit()


threadSoc = threading.Thread(target=mensagens)
threadSoc.start()
threadGame = threading.Thread(target=Game)
threadGame.start()
print("iniprou")
# send("OI galera")