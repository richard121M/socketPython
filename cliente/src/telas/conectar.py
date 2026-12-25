import pygame

def Escrever():
    LARGURA, ALTURA = 400, 300
    FPS = 60
    pygame.init()
    tela = pygame.display.set_mode((LARGURA, ALTURA), pygame.RESIZABLE)
    pygame.display.set_caption("jogo das pulgas")
    relogio = pygame.time.Clock()

    base_font = pygame.font.Font(None,32)
    user_text = ''

    rodando = True


    while rodando:
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                rodando = False
                break
            if evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_BACKSPACE:
                    user_text = user_text[:-1]
                elif evento.key == pygame.K_KP_ENTER or evento.key == pygame.K_RETURN:
                    rodando = False
                    return user_text
                elif len(user_text) < 15 and (evento.unicode.isdigit() or evento.unicode == "."):
                    user_text += evento.unicode
                else:
                    print("só pode digitar numros")
                    
        tela.fill((30, 30, 30))  # Cor de fundo em RGB
        text_surface = base_font.render(user_text,True,(255,255,255))
        texto_rect = text_surface.get_rect(center=(LARGURA // 2, ALTURA // 2))

        recLabel = pygame.Rect(texto_rect.x,texto_rect.y,220,38)
        recLabel.center = (LARGURA // 2, ALTURA // 2)
        
        pygame.draw.rect(tela,(255,255,255),recLabel,2)
        tela.blit(text_surface,texto_rect)
        
        text_surface = base_font.render("IP para se Connctar:",True,(255,255,255))
        texto2rect = text_surface.get_rect(center=(LARGURA // 2, (ALTURA // 2) - 32))

        tela.blit(text_surface,texto2rect)
        
        pygame.display.flip()
        relogio.tick(FPS)
    pygame.quit()