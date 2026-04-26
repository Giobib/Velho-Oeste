import pygame
from pygame.locals import*
from sys import exit
from time import sleep
import os

pygame.init()

diretorio_principal = os.path.dirname(__file__)
diretorio_imagens = os.path.join(diretorio_principal, 'imagens')
diretorio_sons = os.path.join(diretorio_principal, 'sons')

largura = 854
altura = 480

BRANCO = (255,255,255)

tela = pygame.display.set_mode((largura, altura))
pygame.display.set_caption('JOGO VELHO OESTE')

sprite_sheet = pygame.image.load(os.path.join(diretorio_imagens, 'sprite_sheet.png')).convert_alpha()

pontos_p1 = 0
pontos_p2 = 0 

tempo_total = 11  # 10 segundos para o temporizador mais 1 de delay

# Inicializando o tempo decorrido
inicio_tempo = pygame.time.get_ticks()  # Tempo inicial (em milissegundos)
tempo_decorrido = 0  # Tempo decorrido desde o início

class Player1(pygame.sprite.Sprite):
    def __init__(self):
        pygame.sprite.Sprite.__init__(self)
        self.sprites_p1 = []
        for i in range(2):
            img_p1 = sprite_sheet.subsurface((i*32,0), (32,32))
            img_p1 = pygame.transform.scale(img_p1, (32*6,32*6))
            self.sprites_p1.append(img_p1)
        self.index_p1 = 0
        self.image = self.sprites_p1[self.index_p1]
        self.rect = self.image.get_rect()
        self.rect.topleft = (100,250)

    def update(self):
        if self.index_p1 > 1:
            self.index_p1 = 0
        self.image = self.sprites_p1[int(self.index_p1)]
        self.index_p1 = 0

todas_as_sprites = pygame.sprite.Group()
player1 = Player1()
todas_as_sprites.add(player1)

class Player2(pygame.sprite.Sprite):
    def __init__(self):
        pygame.sprite.Sprite.__init__(self)
        self.sprites_p2 = []
        for i in range(2,4):
            img_p2 = sprite_sheet.subsurface((i*32,0), (32,32))
            img_p2 = pygame.transform.scale(img_p2, (32*6,32*6))
            self.sprites_p2.append(img_p2)
        self.index_p2 = 0
        self.image = self.sprites_p2[self.index_p2]
        self.rect = self.image.get_rect()
        self.rect.topleft = (600,250)

    def update(self):
        if self.index_p2 > 1:
            self.index_p2 = 0
        self.image = self.sprites_p2[int(self.index_p2)]
        self.index_p2 = 0

player2 = Player2()
todas_as_sprites.add(player2)

imagem_fundo = pygame.image.load(os.path.join(diretorio_imagens, 'imagem_fundo.jpg')).convert_alpha()
imagem_fundo_1 = pygame.image.load(os.path.join(diretorio_imagens, 'imagem_fundo_1.jpg')).convert_alpha()
imagem_fundo_2 = pygame.image.load(os.path.join(diretorio_imagens, 'imagem_fundo_2.jpg')).convert_alpha()
imagem_fundo_3 = pygame.image.load(os.path.join(diretorio_imagens, 'imagem_fundo_3.jpg')).convert_alpha()
imagem_fundo_pow = pygame.image.load(os.path.join(diretorio_imagens, 'imagem_fundo_pow.jpg')).convert_alpha()
imagem_fundo_p1 = pygame.image.load(os.path.join(diretorio_imagens, 'imagem_fundo_p1.jpg')).convert_alpha()
imagem_fundo_p2 = pygame.image.load(os.path.join(diretorio_imagens, 'imagem_fundo_p2.jpg')).convert_alpha()
imagem_fundo_empate = pygame.image.load(os.path.join(diretorio_imagens, 'imagem_fundo_empate.jpg')).convert_alpha()
imagem_fundo_inicio = pygame.image.load(os.path.join(diretorio_imagens, 'imagem_fundo_inicio.jpg')).convert_alpha()

pygame.mixer.music.set_volume(0.2)
pygame.image.load(os.path.join(diretorio_imagens, 'sprite_sheet.png')).convert_alpha()
musica_de_fundo = pygame.mixer.music.load(os.path.join(diretorio_sons, 'fundo.mp3'))
pygame.mixer.music.play(-1)

som_tiro = pygame.mixer.Sound(os.path.join(diretorio_sons, 'arma_som.wav'))

fonte = pygame.font.SysFont('arial', 50, True, True) 

frames = pygame.time.Clock()

time = 5

inicio = True

contagem = 0

aleatorio = True

while True:
    while aleatorio:
        frames.tick(15)
        for event in pygame.event.get():
            if event.type == QUIT:
                pygame.quit()
                exit()  
            if event.type == KEYDOWN:
                if event.key == K_r:
                    aleatorio = False
        tela.blit(imagem_fundo_inicio, (0, 0))
        pygame.display.update()
        
    while contagem <= 4:
        frames.tick(1)
        for event in pygame.event.get():
            if event.type == QUIT:
                pygame.quit()
                exit()
        if contagem == 1:
            tela.blit(imagem_fundo_1, (0, 0))
        elif contagem == 2:
            tela.blit(imagem_fundo_2, (0, 0))
        elif contagem == 3:
            tela.blit(imagem_fundo_3, (0, 0))
        contagem += 1
        if contagem == 4:
            inicio_tempo = pygame.time.get_ticks()  # Tempo inicial (em milissegundos)
        pygame.display.update()
    # Ajuste a taxa de atualização para 60 FPS
    # Calculando o tempo decorrido em segundos
    frames.tick(15)

    tempo_decorrido = (pygame.time.get_ticks() - inicio_tempo) / 1000  # Convertendo para segundos

    if tempo_decorrido >= tempo_total:
        tempo_decorrido = tempo_total  # Garantir que o tempo não ultrapasse o limite definido
    
    # Calcular os segundos restantes
    segundos_restantes = tempo_total - tempo_decorrido
    tela.fill(BRANCO)
    mensagem_pontos_p1 = f'{pontos_p1}'
    texto_pontos_p1 = fonte.render(mensagem_pontos_p1, True, (0,0,0))
    mensagem_pontos_p2 = f'{pontos_p2}'
    texto_pontos_p2 = fonte.render(mensagem_pontos_p2, True, (0,0,0))
    for event in pygame.event.get():
        if event.type == QUIT:
            pygame.quit()
            exit()
        if event.type == KEYDOWN:
            if event.key == K_a:
                pontos_p1 += 1
                player1.index_p1 += 1
            if event.key == K_l:
                pontos_p2 += 1
                player2.index_p2 += 1
    
    mensagem_timer = f'{segundos_restantes:.0f}'
    texto_timer = fonte.render(mensagem_timer, True, (0,0,0))

    tela.blit(imagem_fundo, (0, 0))
    tela.blit(texto_pontos_p1,(182,220)) 
    tela.blit(texto_pontos_p2,(698,220))
    tela.blit(texto_timer,(largura//2,40))
    todas_as_sprites.draw(tela)
    todas_as_sprites.update()
    pygame.display.flip()

    while segundos_restantes == 0:
        frames.tick(1)
        tela.fill((255,255,255)) 
        for event in pygame.event.get():
            if event.type == QUIT:
                pygame.quit()
                exit()
        if time == 5:
            som_tiro.play()
        tela.blit(imagem_fundo_pow, (0, 0))
        time -= 1
        if time <= 0:
            if pontos_p1 > pontos_p2:
                tela.blit(imagem_fundo_p1, (0, 0))
            elif pontos_p2 > pontos_p1:
                tela.blit(imagem_fundo_p2, (0, 0))
            elif pontos_p1 == pontos_p2:
                tela.blit(imagem_fundo_empate, (0, 0))
        pygame.display.update()