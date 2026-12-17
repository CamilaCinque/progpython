import pygame as pg

pg.init()

largura_tela = 500
altura_tela = 500
tela = pg.display.set_mode((largura_tela, altura_tela))
pg.display.set_caption("menu!")

branco = (255, 255, 255)

fonte = pg.font.Font(None, 80)

rodando = True

while rodando: 

    for event in pg.event.get():
        if event.type == pg.QUIT:
            rodando = False

    texto = fonte.render(f"VENCEU!", True, branco)
    tela.blit(texto, (largura_tela/2 - texto.get_width()/2, altura_tela/2 - texto.get_height()/2))   

    pg.display.flip()

pg.quit()

print(""" menu:

01. ping-pong
02. acerte ao alvo
03. snake

""")

opcao = int(input("informe o número do jogo que deseja jogar: "))

match opcao:

    case 1:
        import pong

    case 2: 
        import acerteoalvo

    case 3:
        import snake

    case _:
        print("opção inválida, tente novamente!")