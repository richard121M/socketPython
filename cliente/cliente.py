import socket
import threading
import pygame
import json

from src.telas.conectar import *

HEADER = 64
PORT = 5050
# pega o ip da maquina
FORMAT = 'utf-8'
DISCONNECT_MESSAGE = "DISCONNECTOU"


Playerlista = [[0,0]]


def recv_exato(n):
    """Lê exatamente n bytes do servidor."""
    dados = b''
    while len(dados) < n:
        parte = client.recv(n - len(dados))
        if not parte:
            return None  # servidor fechou a conexão
        dados += parte
    return dados


def send(msg):
    message = msg.encode(FORMAT)
    msg_length = len(message)
    send_length = str(msg_length).encode(FORMAT)

    send_length += b' ' * (HEADER - len(send_length))

    client.send(send_length)
    client.send(message)

def mensagens():
    global Playerlista
    while True:
        cabecalho = recv_exato(HEADER)
        if cabecalho is None:
            break
        tamanho = int(cabecalho.decode(FORMAT).strip())
        dados = recv_exato(tamanho)
        if dados is None:
            break
        Playerlista = json.loads(dados.decode(FORMAT))
        # print(Playerlista[0])
    print("conexão com o servidor encerrada")

        

def Game():
    LARGURA, ALTURA = 400, 300
    FPS = 60
    global Playerlista
    pygame.init()
    tela = pygame.display.set_mode((LARGURA, ALTURA), pygame.RESIZABLE)
    pygame.display.set_caption("jogo das pulgas")
    relogio = pygame.time.Clock()

    base_font = pygame.font.Font(None,32)
    user_text = 'a'

    player = pygame.Vector2(0,0)

    rect = pygame.Rect(0, 0, 10, 10)

    rect.x = LARGURA//2
    rect.y = ALTURA//2

    rodando = True

    anti = [0,0]
    while rodando:
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                rodando = False
                send(DISCONNECT_MESSAGE)
                break

        cor_ativa = pygame.Color("dodgerblue2")
        cor_outros = pygame.Color(255,0,0,0)
        teclas = pygame.key.get_pressed()
        rect.move_ip(teclas[pygame.K_d] - teclas[pygame.K_a],teclas[pygame.K_s] - teclas[pygame.K_w])
        playPosi = [rect.x,rect.y]
             
        if (playPosi != anti):
            send(f"{playPosi[0]}, {playPosi[1]}")
            anti = playPosi
        tela.fill((30, 30, 30))  # Cor de fundo em RGB
        for p in Playerlista:
            ret = pygame.Rect(p[0], p[1], 10, 10)
            pygame.draw.rect(tela, cor_outros, ret, 2)
        pygame.draw.rect(tela, cor_ativa, rect, 2)
        
        pygame.display.flip()
        relogio.tick(FPS)
    pygame.quit()

SERVER : str = Escrever() 
if (len(SERVER) > 9):
    ADDR = (SERVER, PORT)

    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client.connect(ADDR)
    threadSoc = threading.Thread(target=mensagens)
    threadSoc.start()
    Game()
print("Terminou o jogo")
# send("OI galera")