import pygame
from code.const import PLATFORM_HEIGHT, COLOR_GREEN, COLOR_DARK_GRAY


class Platform(pygame.sprite.Sprite):
    
    def __init__(self, x, y, width):
        super().__init__()
        
        self.width = width
        self.height = PLATFORM_HEIGHT
        
        # Criar superfície da plataforma
        self.image = pygame.Surface((width, PLATFORM_HEIGHT))        
       
        self.image.fill(COLOR_DARK_GRAY)
        
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        
        # Para plataformas móveis
        self.move_speed = 2
        self.move_direction = 1
        self.move_range = 100
        self.start_x = x
    
    def draw(self, screen):
        screen.blit(self.image, self.rect)
