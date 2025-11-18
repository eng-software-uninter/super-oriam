"""
Constantes do jogo
"""

import pygame

# Configurações da janela
WINDOW_WIDTH = 800
WINDOW_HEIGHT = 600
GAME_TITLE = "Super Oiram"
FPS = 60

# Cores
COLOR_WHITE = (255, 255, 255)
COLOR_BLACK = (0, 0, 0)
COLOR_RED = (255, 0, 0)
COLOR_GREEN = (0, 255, 0)
COLOR_DARK_GREEN = (34, 59, 41)
COLOR_BLUE = (0, 0, 255)
COLOR_YELLOW = (255, 255, 0)
COLOR_GRAY = (128, 128, 128)
COLOR_DARK_GRAY = (64, 64, 64)
COLOR_SKY_BLUE = (135, 206, 235)

# Física do jogo
GRAVITY = 0.8
JUMP_STRENGTH = -15
PLAYER_SPEED = 5
PLAYER_WIDTH = 40
PLAYER_HEIGHT = 50

# Inimigos
ENEMY_SPEED = 2
ENEMY_WIDTH = 40
ENEMY_HEIGHT = 40

# Plataformas
PLATFORM_HEIGHT = 20
GROUND_HEIGHT = 50

# Moedas
COIN_SIZE = 25
COIN_VALUE = 10

# Estados do jogo
GAME_STATE_MENU = "menu"
GAME_STATE_PLAYING = "playing"
GAME_STATE_PAUSED = "paused"
GAME_STATE_GAME_OVER = "game_over"
GAME_STATE_VICTORY = "victory"

# Teclas
KEY_LEFT = pygame.K_LEFT
KEY_RIGHT = pygame.K_RIGHT
KEY_JUMP = pygame.K_SPACE
KEY_PAUSE = pygame.K_p
KEY_ENTER = pygame.K_RETURN
KEY_ESC = pygame.K_ESCAPE

# Evitar erro de importação circular
import pygame
