"""
Classe do jogador
"""
import pygame
from code.const import (
    PLAYER_SPEED, PLAYER_WIDTH, PLAYER_HEIGHT,
    GRAVITY, JUMP_STRENGTH, COLOR_RED, COLOR_WHITE,
    WINDOW_HEIGHT, GROUND_HEIGHT
)


class Player(pygame.sprite.Sprite):
    """Classe que representa o jogador"""
    
    def __init__(self, x, y):
        super().__init__()

        self.image = pygame.transform.scale(pygame.image.load("assets/player.png"), (PLAYER_WIDTH, PLAYER_HEIGHT))

        self.original_image = pygame.image.load("assets/player.png")
        self.original_image = pygame.transform.scale(self.original_image, (PLAYER_WIDTH, PLAYER_HEIGHT))
        
        self.image = self.original_image

        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        
        # Física
        self.velocity_y = 0
        self.velocity_x = 0
        self.on_ground = False
        self.direction = 1  # 1 = direita, -1 = esquerda
        
        # Vida e pontuação
        self.lives = 3
        self.score = 0
        self.coins = 0

        try:
            self.jump_sound = pygame.mixer.Sound("assets/jump.wav")
            self.jump_sound.set_volume(0.3)  # Volume de 30%
        except:
            self.jump_sound = None
            print("Aviso: Som de pulo não encontrado")

        try:
            self.coin_sound = pygame.mixer.Sound("assets/coin.wav")
            self.coin_sound.set_volume(0.4)  # Volume de 40%
        except:
            self.coin_sound = None
            print("Aviso: Som de moeda não encontrado")        
        
    def update(self, platforms):
        # Movimento horizontal
        keys = pygame.key.get_pressed()
        self.velocity_x = 0
        
        if keys[pygame.K_LEFT]:
            self.velocity_x = -PLAYER_SPEED
            self.direction = -1
        if keys[pygame.K_RIGHT]:
            self.velocity_x = PLAYER_SPEED
            self.direction = 1
        
        if self.direction == 1:
            # Olhando para direita (imagem original)
            self.image = self.original_image
        else:
            # Olhando para esquerda (imagem espelhada)
            self.image = pygame.transform.flip(self.original_image, True, False)

        # Aplicar movimento horizontal
        self.rect.x += self.velocity_x
        
        # Checar colisão horizontal com plataformas
        self.check_horizontal_collision(platforms)
        
        # Aplicar gravidade
        self.velocity_y += GRAVITY
        self.rect.y += self.velocity_y
        
        # Checar se está no chão
        self.on_ground = False
        
        # Colisão com o chão
        if self.rect.bottom >= WINDOW_HEIGHT - GROUND_HEIGHT:
            self.rect.bottom = WINDOW_HEIGHT - GROUND_HEIGHT
            self.velocity_y = 0
            self.on_ground = True
        
        # Checar colisão vertical com plataformas
        self.check_vertical_collision(platforms)
        
        # Limitar movimento na tela
        if self.rect.left < 0:
            self.rect.left = 0
        if self.rect.right > 800:  # Limita até onde pode ir à direita
            self.rect.right = 800
        
    def check_horizontal_collision(self, platforms):
        for platform in platforms:
            if self.rect.colliderect(platform.rect):
                if self.velocity_x > 0:  # Movendo para direita
                    self.rect.right = platform.rect.left
                elif self.velocity_x < 0:  # Movendo para esquerda
                    self.rect.left = platform.rect.right
    
    def check_vertical_collision(self, platforms):
        for platform in platforms:
            if self.rect.colliderect(platform.rect):
                if self.velocity_y > 0:  # Caindo
                    self.rect.bottom = platform.rect.top
                    self.velocity_y = 0
                    self.on_ground = True
                elif self.velocity_y < 0:  # Subindo
                    self.rect.top = platform.rect.bottom
                    self.velocity_y = 0
    
    def jump(self):
        if self.on_ground:
            self.velocity_y = JUMP_STRENGTH
            self.on_ground = False

        if self.jump_sound:
            self.jump_sound.play()
    
    def collect_coin(self, value):
        self.coins += 1
        self.score += value

        if self.coin_sound:
            self.coin_sound.play()
    
    def hit(self):
        """Jogador é atingido"""
        self.lives -= 1
        return self.lives <= 0
    
    def draw(self, screen):
        """Desenha o jogador na tela"""
        screen.blit(self.image, self.rect)
