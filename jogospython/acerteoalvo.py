import pygame as pg
import random as rd

pg.init()
# pg.mixer.init()
# pg.mixer.init()
# pg.mixer.init()
# pg.mixer.init()
pg.mixer.init()

# (display)

largura_tela = 800
altura_tela = 600
tamanho_alvo = 25
tela = pg.display.set_mode((largura_tela, altura_tela))
pg.display.set_caption("acerte o alvo")



alvo_rect = pg.Rect(375, 275, tamanho_alvo, tamanho_alvo)

# (cores (RGB))

preto = (0, 0, 0)
vermelho = (255, 0, 0)
branco = (255, 255, 255)
azul = (0, 0, 139)
amarelo = (207, 255, 4)

# (criando o loop principal)

relogio = pg.time.Clock()
rodando = True
contador = 0

# (pontuação)

pontos = 0
fonte = pg.font.SysFont("bahnschrift", 35)

som_erro = pg.mixer.Sound("audios/risada01.mp3")
while rodando :

    # (01. eventos)

    for event in pg.event.get() :
        if event.type == pg.QUIT:
            rodando = False

        if event.type == pg.MOUSEBUTTONDOWN:

                if alvo_rect.collidepoint(event.pos):

                    # (calcula uma nova posição no eixo x aleatoriamente)
                    alvo_rect.x = rd.randrange(0, largura_tela - tamanho_alvo)

                    # (calcula uma nova posição no eixo y aleatoriamente)
                    alvo_rect.y = rd.randrange(0, altura_tela - tamanho_alvo)

                    pontos += 1

                else :

                    # (calcula uma nova posição no eixo x aleatoriamente)
                    alvo_rect.x = rd.randrange(0, largura_tela - tamanho_alvo)

                    # (calcula uma nova posição no eixo y aleatoriamente)
                    alvo_rect.y = rd.randrange(0, altura_tela - tamanho_alvo)

                    pontos -= 2         

                    som_erro.play()
                    
    # (02. lógica)

    # (03. desenho da tela)

    tela.fill(preto)

    pg.draw.rect(tela, branco, alvo_rect)

    texto_ponto = fonte.render(f"pontos: {pontos}", True, branco)

    # (desenha o texto na tela)
    tela.blit(texto_ponto, (10, 10))

    # (04. atualizações)

    pg.display.flip()
    relogio.tick(60)

pg.quit()