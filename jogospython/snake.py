import pygame
import random

# Inicializa o Pygame
pygame.init()

# --- Constantes de Configuração ---
TAMANHO_BLOCO = 20
GRID_LARGURA = 30  # 600 pixels / 20 = 30 blocos
GRID_ALTURA = 20   # 400 pixels / 20 = 20 blocos

# Largura e altura em pixels
LARGURA_TELA = GRID_LARGURA * TAMANHO_BLOCO
ALTURA_TELA = GRID_ALTURA * TAMANHO_BLOCO

VELOCIDADE_INICIAL = 10

# Cores (RGB)
PRETO = (0, 0, 0)
BRANCO = (255, 255, 255)
VERMELHO = (255, 0, 0)
VERDE = (0, 255, 0)

# Cria a tela e o relógio
tela = pygame.display.set_mode((LARGURA_TELA, ALTURA_TELA))
pygame.display.set_caption('SENAI Snake')
relogio = pygame.time.Clock()

# Fonte para pontuação
fonte = pygame.font.SysFont("bahnschrift", 25)


# --- Funções Auxiliares ---

def exibir_pontuacao(pontos):
    """Função para renderizar e exibir a pontuação na tela."""
    valor = fonte.render("Pontuação: " + str(pontos), True, BRANCO)
    tela.blit(valor, [10, 10])

def mensagem(msg, cor):
    """Função para exibir mensagens centralizadas na tela."""
    texto_surface = fonte.render(msg, True, cor)
    # Centraliza a mensagem na tela
    texto_rect = texto_surface.get_rect(center=(LARGURA_TELA / 2, ALTURA_TELA / 2))
    tela.blit(texto_surface, texto_rect)


# --- Classes do Jogo ---

class Comida:
    """ Representa a comida que a cobra deve comer. """
    def __init__(self):
        self.cor = VERMELHO
        # Gera a primeira posição
        self.gerar_nova_posicao()
        
    def desenhar(self, tela):
        # Na hora de desenhar, multiplicamos pela grade
        pygame.draw.rect(tela, self.cor, [self.x * TAMANHO_BLOCO, 
                                         self.y * TAMANHO_BLOCO, 
                                         TAMANHO_BLOCO, 
                                         TAMANHO_BLOCO])
                                         
    def gerar_nova_posicao(self):
        # Gera uma nova posição aleatória na GRADE
        self.x = random.randrange(0, GRID_LARGURA)
        self.y = random.randrange(0, GRID_ALTURA)

class Cobra:
    """ Representa a cobra controlada pelo jogador. """
    def __init__(self):
        self.cor = VERDE
        # A cobra começa parada no centro da GRADE
        x_inicial = GRID_LARGURA // 2
        y_inicial = GRID_ALTURA // 2
        # O corpo é uma lista de coordenadas [x, y]
        self.corpo = [ [x_inicial, y_inicial] ]
        # Direção (x, y) - (0, 0) é parada
        self.direcao = (0, 0)
        
    def desenhar(self, tela):
        # Desenha cada bloco do corpo
        for bloco in self.corpo:
            pygame.draw.rect(tela, self.cor, [bloco[0] * TAMANHO_BLOCO, 
                                              bloco[1] * TAMANHO_BLOCO, 
                                              TAMANHO_BLOCO, 
                                              TAMANHO_BLOCO])
                                              
    def mudar_direcao(self, tecla):
        # Pega a direção atual (ex: (0, 1) -> descendo)
        (dx, dy) = self.direcao
        
        # Impede a cobra de inverter a direção (ex: não pode subir se estava descendo)
        if tecla == pygame.K_UP and dy == 0:
            self.direcao = (0, -1) # Sobe
        elif tecla == pygame.K_DOWN and dy == 0:
            self.direcao = (0, 1)  # Desce
        elif tecla == pygame.K_LEFT and dx == 0:
            self.direcao = (-1, 0) # Esquerda
        elif tecla == pygame.K_RIGHT and dx == 0:
            self.direcao = (1, 0)  # Direita
            
    def mover(self, crescer=False):
        # Se a cobra está parada, não faz nada
        if self.direcao == (0, 0):
            return
            
        # 1. Pega a cabeça atual (e faz uma cópia)
        cabeca_atual = self.corpo[0].copy()
        
        # 2. Calcula a nova posição da cabeça
        (dx, dy) = self.direcao
        nova_cabeca = [cabeca_atual[0] + dx, cabeca_atual[1] + dy]
        
        # 3. Adiciona a nova cabeça no início da lista
        self.corpo.insert(0, nova_cabeca)
        
        # 4. Remove o rabo, SÓ SE não for crescer
        if not crescer:
            self.corpo.pop()
            
    def checar_colisao(self):
        cabeca = self.corpo[0]
        
        # 1. Checar colisão com as paredes (usando a GRADE)
        if (cabeca[0] >= GRID_LARGURA or cabeca[0] < 0 or 
            cabeca[1] >= GRID_ALTURA or cabeca[1] < 0):
            return True # Bateu na parede
            
        # 2. Checar colisão com o próprio corpo
        for bloco in self.corpo[1:]:
            if cabeca[0] == bloco[0] and cabeca[1] == bloco[1]:
                return True # Bateu no corpo
        
        return False

# --- Função Principal do Jogo ---

def loop_jogo():
    game_over = False  # Controla o fim do jogo (reinicia)
    game_exit = False  # Controla o fechamento da aplicação
    
    # --- Cria os objetos ---
    cobra = Cobra()
    comida = Comida()
    
    # --- Variáveis do Jogo ---
    pontos = 0
    velocidade_atual = VELOCIDADE_INICIAL

    # Loop principal do jogo
    while not game_exit:
        
        # Loop para quando o jogador perde
        while game_over == True:
            tela.fill(PRETO)
            mensagem("Pressione C para jogar de novo ou ESC para sair.", VERMELHO)
            exibir_pontuacao(pontos)
            pygame.display.update()

            for event in pygame.event.get():
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        game_exit = True
                        game_over = False
                    if event.key == pygame.K_c:
                        loop_jogo() # Reinicia o jogo

        # --- 1. Eventos ---
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                game_exit = True
            if event.type == pygame.KEYDOWN:
                cobra.mudar_direcao(event.key)

        # --- 2. Lógica do Jogo ---
        
        # Pega a posição da cabeça da cobra
        cabeca = cobra.corpo[0]
        
        # Checa se comeu
        if cabeca[0] == comida.x and cabeca[1] == comida.y:
            comida.gerar_nova_posicao()
            pontos += 10
            # Aumenta a velocidade a cada 30 pontos
            if pontos % 30 == 0:
                velocidade_atual += 1
            
            cobra.mover(crescer=True)
        else:
            cobra.mover(crescer=False)
            
        # Checa se bateu
        if cobra.checar_colisao():
            game_over = True
        
        # --- 3. Desenho ---
        tela.fill(PRETO)
        comida.desenhar(tela)
        cobra.desenhar(tela)
        exibir_pontuacao(pontos)
        
        pygame.display.update()
        
        # Controla o FPS (velocidade do jogo)
        relogio.tick(velocidade_atual)

    # Fim do jogo
    pygame.quit()
    quit()

# Inicia o jogo
loop_jogo()