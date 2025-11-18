"""
Classe de inimigo
"""
import pygame
import random
from code.const import ENEMY_SPEED, ENEMY_WIDTH, ENEMY_HEIGHT, COLOR_BLUE, COLOR_WHITE


class Enemy(pygame.sprite.Sprite):
    """Classe que representa um inimigo"""
    
    enemy_options = [
        pygame.image.load("assets/enemy1.png"),
        pygame.image.load("assets/enemy2.png")
    ]

    def __init__(self, x, y, move_range=150):
        super().__init__()

        currentEnemy = random.choice(self.enemy_options)
        self.image = pygame.transform.scale(currentEnemy, (ENEMY_WIDTH, ENEMY_HEIGHT))

        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y

        # Movimento
        self.speed = 1
        self.direction = 1  # 1 = direita, -1 = esquerda
        self.start_x = x
        self.move_range = move_range

    def update(self):
        self.rect.x += self.speed * self.direction

        if((self.rect.x <= (self.start_x - (ENEMY_WIDTH/2))
            or (self.rect.x >= self.start_x + self.move_range - (ENEMY_WIDTH/2)))):
            self.direction *= -1
            self.image = pygame.transform.flip(self.image, True, False)
    
    def draw(self, screen):
        """Desenha o inimigo na tela"""
        screen.blit(self.image, self.rect)
