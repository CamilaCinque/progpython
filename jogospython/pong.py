import pygame as pg
import random as rd

pg.init()
pg.mixer.init()

# (display)

largura_tela = 800
altura_tela = 600
tela = pg.display.set_mode((largura_tela, altura_tela))
pg.display.set_caption("pong")

# (constantes do jogo)

largura_raquete = 15
altura_raquete = 150

velocidade_raquete = 7

# (constantes da bola)

raio_bola = 10
velocidade_bola_x = 5
velocidade_bola_y = 5
pontos_para_vencer = 10

# (cores (RGB))

preto = (0, 0, 0)
branco = (255, 255, 255)

fonte_pontos = pg.font.Font(None, 74)
fonte_vencedor = pg.font.Font(None, 80)

som_bola = pg.mixer.Sound("audios/collect-cut.mp3") 

class Bola:

    def __init__(self, x, y):

        self.rect = pg.Rect(x - raio_bola, y - raio_bola, raio_bola * 2, raio_bola * 2)

        # inicia com velocidade aleatória para x e y

        self.vel_x = velocidade_bola_x * rd.choice((1, -1))
        self.vel_y = velocidade_bola_y * rd.choice((1, -1))

    def desenhar (self, tela):
        pg.draw.ellipse(tela, branco, self.rect)

    def mover(self):

            # atualiza a posição X e Y com base na velocidade
        self.rect.x += self.vel_x
        self.rect.y += self.vel_y

    def verificar_colisao(self, raquete01, raquete02):

        # colisão com as paredes
        if self.rect.top <= 0 or self.rect.bottom >= altura_tela:
            self.vel_y *= -1 

        # colisão com a raquete 01 (TEM que ter .rect aqui dentro)
        if self.rect.colliderect(raquete01.rect):
            self.vel_x *= -1 
            self.vel_x *= 1.05
            raquete01.velocidade *= 1.10
            som_bola.play()

        # colisão com a raquete 02 (TEM que ter .rect aqui dentro)
        if self.rect.colliderect(raquete02.rect):
            self.vel_x *= -1 
            self.vel_x *= 1.05
            raquete02.velocidade *= 1.10
            som_bola.play()

    def resetar_velocidade(self):
        self.velocidade = velocidade_raquete

    def resetar(self):

        # move a bola de volta ao centro
        self.rect.x = largura_tela / 2 - raio_bola
        self.rect.y = altura_tela / 2 - raio_bola

        # inverte a direção e dá uma pausa
        self.vel_x *= -1
        self.vel_y = velocidade_bola_y * rd.choice((1, -1))
        pg.time.delay(500)

class raquete:

    # (o 'rect' armazena a posição (x,y) e o tamanho)
    def __init__(self, x, y):
        self.rect = pg.Rect(x, y, largura_raquete, altura_raquete)
        self.velocidade = velocidade_raquete

    # (ensina a raquete a se desenhar)  
    def desenhar(self, tela):
        pg.draw.rect(tela, branco, self.rect)

    def mover(self, tecla_cima, tecla_baixo):

        # pega um "dicionário" de todas as teclas que estão pressionadas
        teclas = pg.key.get_pressed()

        # checa a tecla CIMA E se a raquete não saiu da tela
        if teclas[tecla_cima] and self.rect.top > 0:
            self.rect.y -= self.velocidade

        # checa a tecla BAIXO E se a raquete não saiu da tela
        if teclas[tecla_baixo] and self.rect.bottom < altura_tela:
            self.rect.y += self.velocidade

#   objetos do jogo:

bola = Bola(largura_tela / 2, altura_tela / 2)

# posição: 10 pixels da esquerda, e centralizada na altura

raquete01 = raquete(10, altura_tela / 2 - altura_raquete / 2)
raquete02 = raquete(largura_tela - largura_raquete - 10, altura_tela / 2 - altura_raquete / 2)

pontos01 = 0
pontos02 = 0
vencedor = None

relogio = pg.time.Clock()

rodando = True

som_fundo = pg.mixer.Sound("audios/ping-pong.mp3") 

while rodando: 

    for event in pg.event.get():
        if event.type == pg.QUIT:
            rodando = False

    # 04. lógica do jogo

    # diz para a raquete01 se mover usando W (cima) e S (baixo)
    if not vencedor:

        raquete01.mover(pg.K_w, pg.K_s)
        raquete02.mover(pg.K_UP, pg.K_DOWN)

        bola.mover()

                # SEM .rect aqui!
        bola.verificar_colisao(raquete01, raquete02)


    # pontuação
    if bola.rect.left < 0 :
        pontos02 += 1
        bola.resetar()

    if bola.rect.right > largura_tela :
        pontos01 += 1
        bola.resetar()

    if pontos01 >= pontos_para_vencer:
        vencedor = "jogador 01"

    if pontos02 >= pontos_para_vencer:
        vencedor = "jogador 02"

    # 02. desenho

    tela.fill(preto)

    if vencedor:

        texto = fonte_vencedor.render(f"{vencedor} VENCEU!", True, branco)
        tela.blit(texto, (largura_tela/2 - texto.get_width()/2, altura_tela/2 - texto.get_height()/2))
    
    else:

        # som_fundo.play()

        pg.draw.aaline(tela, branco, (largura_tela / 2, 0), (largura_tela / 2, altura_tela))

        # se o jogo está rolando, desenha o jogo
        raquete01.desenhar(tela)
        raquete02.desenhar(tela)
        bola.desenhar(tela)

        # desenha a pontuação
        texto_p1 = fonte_pontos.render(str(pontos01), True, branco)
        tela.blit(texto_p1, (largura_tela/4, 20))

        texto_p2 = fonte_pontos.render(str(pontos02), True, branco)
        tela.blit(texto_p2, (largura_tela * 3/4 - texto_p2.get_width(), 20))

    pg.display.flip()
    relogio.tick(60)

pg.quit()

