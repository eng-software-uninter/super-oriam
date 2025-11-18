"""
Classe de moeda
"""
import pygame
from code.const import COIN_SIZE, COIN_VALUE, COLOR_YELLOW


class Coin(pygame.sprite.Sprite):
    """Classe que representa uma moeda coletável"""
    
    def __init__(self, x, y):
        super().__init__()
        
        # Criar superfície da moeda
        self.image = pygame.Surface((COIN_SIZE, COIN_SIZE), pygame.SRCALPHA)
        
        # Desenhar círculo amarelo
        pygame.draw.circle(self.image, COLOR_YELLOW, 
                          (COIN_SIZE // 2, COIN_SIZE // 2), 
                          COIN_SIZE // 2)
        
        # Adicionar brilho
        pygame.draw.circle(self.image, (255, 255, 150), 
                          (COIN_SIZE // 2 - 3, COIN_SIZE // 2 - 3), 
                          5)
        
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        
        self.value = COIN_VALUE
        
        # Animação
        self.animation_offset = 0
        self.animation_speed = 0.1
    
    def update(self):
        """Atualiza a animação da moeda"""
        self.animation_offset += self.animation_speed
        # Efeito de flutuação
        self.rect.y += pygame.math.Vector2(0, 1).rotate(self.animation_offset * 10).y * 0.1
    
    def draw(self, screen):
        """Desenha a moeda na tela"""
        screen.blit(self.image, self.rect)
