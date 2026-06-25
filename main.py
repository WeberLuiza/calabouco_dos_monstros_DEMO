import pygame
import sys
import random

# Inicialização do Pygame e do Mixer de Áudio
pygame.init()
pygame.mixer.init()

# Configurações da Janela
LARGURA, ALTURA = 800, 600
tela = pygame.display.set_mode((LARGURA, ALTURA))
pygame.display.set_caption("Demo RPG - O Calabouço")

# Cores do Sistema
BRANCO = (255, 255, 255)
PRETO = (0, 0, 0)

# CARREGANDO AS IMAGENS

try:
    img_heroi = pygame.image.load("assets/heroi.png").convert_alpha()
    img_bau = pygame.image.load("assets/bau.png").convert_alpha()
    img_monstro1 = pygame.image.load("assets/monstro.png").convert_alpha()
    img_monstro2 = pygame.image.load("assets/monstro2.png").convert_alpha()

    # Backgrounds
    img_fundo_menu = pygame.image.load("assets/fundo_menu.png").convert()
    img_fundo1 = pygame.image.load("assets/fundo1.png").convert()
    img_fundo2 = pygame.image.load("assets/fundo2.png").convert()
except pygame.error as e:
    print(f"Erro ao carregar imagens! Verifique a pasta 'assets'. Detalhes: {e}")
    pygame.quit()
    sys.exit()

# Redimensionando as imagens os personagens para 50x50 pixels
img_heroi = pygame.transform.scale(img_heroi, (50, 50))
img_bau = pygame.transform.scale(img_bau, (50, 50))
img_monstro1 = pygame.transform.scale(img_monstro1, (50, 50))
img_monstro2 = pygame.transform.scale(img_monstro2, (50, 50))

# Redimensionando os Backgrounds para o tamanho da janela (800x600)
img_fundo_menu = pygame.transform.scale(img_fundo_menu, (LARGURA, ALTURA))
img_fundo1 = pygame.transform.scale(img_fundo1, (LARGURA, ALTURA))
img_fundo2 = pygame.transform.scale(img_fundo2, (LARGURA, ALTURA))

# CARREGANDO OS SONS E FONTE

try:
    som_vitoria = pygame.mixer.Sound("assets/vitoria.wav")
    som_derrota = pygame.mixer.Sound("assets/derrota.wav")
    pygame.mixer.music.load("assets/batalha.wav")
    pygame.mixer.music.set_volume(0.4)

    # Carregando a sua fonte customizada
    fonte = pygame.font.Font("assets/fonte_rpg.ttf", 24)
except pygame.error as e:
    print(f"Erro ao carregar áudios ou fonte! Detalhes: {e}")
    pygame.quit()
    sys.exit()

# configurações dos personagens e do jogo

jogador_rect = img_heroi.get_rect(topleft=(80, 300))
jogador_velocidade = 5

monstro1_rect = img_monstro1.get_rect(topleft=(300, 100))
monstro1_vel_y = 4

monstro2_rect = img_monstro2.get_rect(topleft=(500, 400))
monstro2_vel_x = 4

# Variáveis de Controle das Fases e Estado
estado_jogo = "MENU"
fase_atual = 1
som_tocado = False
lista_baus = []


# Função interna para gerar os baús dependendo da fase

def carregar_fase(fase):
    global lista_baus, jogador_rect, monstro1_vel_y, monstro2_vel_x, monstro1_rect, monstro2_rect

    # O herói começa sempre no mesmo sítio seguro (à esquerda)
    jogador_rect.topleft = (80, 300)

    # Sorteia as posições dos monstros
    monstro1_rect.topleft = (random.randint(200, 700), random.randint(50, 500))
    monstro2_rect.topleft = (random.randint(200, 700), random.randint(50, 500))

    lista_baus = []

    if fase == 1:
        qtd_baus = 3
        monstro1_vel_y = 4
        monstro2_vel_x = 4
    elif fase == 2:
        qtd_baus = 4
        monstro1_vel_y = 6
        monstro2_vel_x = 6

    tentativas = 0  # Conta quantas vezes o computador tentou sortear

    # O loop só roda se não passar de 100 tentativas
    while len(lista_baus) < qtd_baus and tentativas < 100:
        tentativas += 1  # Soma 1 a cada tentativa

        pos_x = random.randint(200, 700)
        pos_y = random.randint(50, 500)
        novo_bau = img_bau.get_rect(topleft=(pos_x, pos_y))

        sobreposto = False
        for bau_existente in lista_baus:
            if novo_bau.colliderect(bau_existente):
                sobreposto = True
                break

        if not sobreposto:
            lista_baus.append(novo_bau)


# Inicializa os baús da primeira fase


carregar_fase(1)

relogio = pygame.time.Clock()
rodando = True

# LOOP PRINCIPAL DO JOGO

while rodando:
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            rodando = False

        # Iniciar o jogo a partir do Menu
        if estado_jogo == "MENU" and evento.type == pygame.KEYDOWN and evento.key == pygame.K_SPACE:
            estado_jogo = "JOGANDO"
            fase_atual = 1
            carregar_fase(1)
            pygame.mixer.music.play(-1)
            som_tocado = False

        # Se o jogador ganhou ou perdeu, pressionar 'R' reinicia tudo e volta pro Menu
        if estado_jogo in ["VITORIA", "DERROTA"] and evento.type == pygame.KEYDOWN:
            if evento.key == pygame.K_r:
                pygame.mixer.stop()
                pygame.mixer.music.stop()
                estado_jogo = "MENU"
                fase_atual = 1
                carregar_fase(1)
                som_tocado = False

    # --- TELA 1: MENU INICIAL ---
    if estado_jogo == "MENU":
        tela.blit(img_fundo_menu, (0, 0))
        tela.blit(fonte.render("O CALABOUÇO DOS MONSTROS (DEMO)", True, BRANCO), (180, 130))
        tela.blit(fonte.render("Controles: W= cima, A= esquerda, S= baixo, D= direita", True, BRANCO), (150, 220))
        tela.blit(fonte.render("Objetivo: Colete TODOS os baús para passar de fase!", True, BRANCO), (110, 270))
        tela.blit(fonte.render("Cuidado com os monstros que guardam o tesouro.", True, BRANCO), (120, 320))
        tela.blit(fonte.render("Pressione SPACE para Iniciar", True, BRANCO), (230, 440))

    # --- TELA 2: JOGO ATIVO ---
    elif estado_jogo == "JOGANDO":
        if fase_atual == 1:
            tela.blit(img_fundo1, (0, 0))
        else:
            tela.blit(img_fundo2, (0, 0))

        # Movimentação do Jogador
        teclas = pygame.key.get_pressed()
        if teclas[pygame.K_a]: jogador_rect.x -= jogador_velocidade
        if teclas[pygame.K_d]: jogador_rect.x += jogador_velocidade
        if teclas[pygame.K_w]: jogador_rect.y -= jogador_velocidade
        if teclas[pygame.K_s]: jogador_rect.y += jogador_velocidade

        if jogador_rect.left < 0: jogador_rect.left = 0
        if jogador_rect.right > LARGURA: jogador_rect.right = LARGURA
        if jogador_rect.top < 0: jogador_rect.top = 0
        if jogador_rect.bottom > ALTURA: jogador_rect.bottom = ALTURA

        # Movimentação do Monstro 1 (Vertical)
        monstro1_rect.y += monstro1_vel_y
        if monstro1_rect.bottom >= ALTURA or monstro1_rect.top <= 0:
            monstro1_vel_y *= -1

            # Movimentação do Monstro 2 (Horizontal)
        monstro2_rect.x += monstro2_vel_x
        if monstro2_rect.right >= LARGURA or monstro2_rect.left <= 0:
            monstro2_vel_x *= -1

        # Desenhar os Baús
        for bau in lista_baus:
            tela.blit(img_bau, bau)

        # Desenhar Personagens
        tela.blit(img_monstro1, monstro1_rect)
        tela.blit(img_monstro2, monstro2_rect)
        tela.blit(img_heroi, jogador_rect)

        # Texto da fase
        texto_fase = fonte.render(f"FASE {fase_atual} - Restam {len(lista_baus)} baus", True, BRANCO)
        tela.blit(texto_fase, (20, 20))

        # Sistema de Colisão com os Baús
        for bau in lista_baus[:]:
            if jogador_rect.colliderect(bau):
                lista_baus.remove(bau)
                if len(lista_baus) == 0:
                    if fase_atual == 1:
                        fase_atual = 2
                        carregar_fase(2)
                    else:
                        estado_jogo = "VITORIA"
                        pygame.mixer.music.stop()

        # Sistema de Colisão com Inimigos (Derrota)
        if jogador_rect.colliderect(monstro1_rect) or jogador_rect.colliderect(monstro2_rect):
            estado_jogo = "DERROTA"
            pygame.mixer.music.stop()

    # --- TELA 3: TELA DE VITÓRIA TOTAL ---
    elif estado_jogo == "VITORIA":
        tela.fill(PRETO)
        tela.blit(fonte.render("VOCÊ ZEROU O JOGO!", True, BRANCO), (260, 200))
        tela.blit(fonte.render("Escapou com o tesouro!", True, BRANCO), (220, 270))
        # Instrução para reiniciar na tela
        tela.blit(fonte.render("Pressione R para voltar ao Menu Principal", True, BRANCO), (160, 380))

        if not som_tocado:
            som_vitoria.play()
            som_tocado = True

            # --- TELA 4: TELA DE DERROTA ---
    elif estado_jogo == "DERROTA":
        tela.fill(PRETO)
        tela.blit(fonte.render("GAME OVER! Os monstros te pegaram.", True, BRANCO), (180, 230))
        # NOVO: Instrução para reiniciar na tela
        tela.blit(fonte.render("Pressione R para voltar ao Menu Principal", True, BRANCO), (160, 350))

        if not som_tocado:
            som_derrota.play()
            som_tocado = True

    pygame.display.flip()
    relogio.tick(60)

pygame.quit()
sys.exit()
