"""
Classe principal do jogo
"""
import pygame
import sys
from code.menu import Menu
from code.const import (
    WINDOW_WIDTH, WINDOW_HEIGHT, COLOR_SKY_BLUE, COLOR_WHITE,
    COLOR_BLACK, COLOR_DARK_GREEN, COLOR_RED, GROUND_HEIGHT,
    GAME_STATE_MENU, GAME_STATE_PLAYING, GAME_STATE_PAUSED,
    GAME_STATE_GAME_OVER, GAME_STATE_VICTORY, COLOR_YELLOW, COLOR_BLUE
)
from code.player import Player
from code.level import Level


class Game:    
    def __init__(self, screen):
        self.screen = screen
        self.state = GAME_STATE_MENU
        
        # Fonte
        self.font_large = pygame.font.Font(None, 72)
        self.font_medium = pygame.font.Font(None, 48)
        self.font_small = pygame.font.Font(None, 36)
        
        # Elementos do jogo
        self.player = None
        self.level = None

        self.menu = Menu(screen)
        
        # Controles
        self.show_controls = True

        self.background = pygame.image.load("assets/bg.png")
        self.background = pygame.transform.scale(self.background, (WINDOW_WIDTH, WINDOW_HEIGHT))
        
        pygame.mixer.music.load("assets/level.mp3")
        pygame.mixer.music.set_volume(0.3)
        pygame.mixer.music.play(-1)  # loop infinito

        self.gameover_sound = pygame.mixer.Sound("assets/gameover.wav")
        self.gameover_sound.set_volume(0.6)  # Volume de 40% 
    
    def start_game(self):
        self.player = Player(50, WINDOW_HEIGHT - GROUND_HEIGHT - 100)
        self.level = Level(1)
        self.state = GAME_STATE_PLAYING
    
    def handle_event(self, event):
        if event.type == pygame.KEYDOWN:
            if self.state == GAME_STATE_MENU:
                result = self.menu.handle_event(event)
                if result == 'start':
                    self.start_game()
                elif result == 'quit':
                    pygame.quit()
                    sys.exit()
            
            # Jogando
            elif self.state == GAME_STATE_PLAYING:
                if event.key == pygame.K_SPACE:
                    self.player.jump()
                elif event.key == pygame.K_p:
                    self.state = GAME_STATE_PAUSED
                elif event.key == pygame.K_ESCAPE:
                    self.state = GAME_STATE_MENU
            
            # Pausado
            elif self.state == GAME_STATE_PAUSED:
                if event.key == pygame.K_p or event.key == pygame.K_RETURN:
                    self.state = GAME_STATE_PLAYING
                elif event.key == pygame.K_ESCAPE:
                    self.state = GAME_STATE_MENU
            
            # Game Over
            elif self.state == GAME_STATE_GAME_OVER:                
                if event.key == pygame.K_RETURN:
                    self.start_game()
                elif event.key == pygame.K_ESCAPE:
                    self.state = GAME_STATE_MENU
            
            # Vitória
            elif self.state == GAME_STATE_VICTORY:
                if event.key == pygame.K_RETURN:
                    self.start_game()
                elif event.key == pygame.K_ESCAPE:
                    self.state = GAME_STATE_MENU
    
    def update(self):
        if self.state == GAME_STATE_PLAYING:
            # Atualizar jogador
            self.player.update(self.level.platforms)
            
            # Atualizar nível
            self.level.update()
            
            # Verificar colisões
            self.level.check_coin_collision(self.player)
            
            if self.level.check_enemy_collision(self.player):
                if self.player.hit():
                    self.state = GAME_STATE_GAME_OVER

                    if self.gameover_sound:
                        self.gameover_sound.play()
            
            # Verificar vitória
            if self.level.check_victory(self.player):
                self.state = GAME_STATE_VICTORY
            
            # Verificar se caiu do mapa
            if self.player.rect.top > WINDOW_HEIGHT:
                if self.player.hit():
                    self.state = GAME_STATE_GAME_OVER
                else:
                    # Reposicionar jogador
                    self.player.rect.x = 50
                    self.player.rect.y = WINDOW_HEIGHT - GROUND_HEIGHT - 100
                    self.player.velocity_y = 0
    
    def draw(self):
        if self.state == GAME_STATE_MENU:
            self.menu.draw()
        elif self.state == GAME_STATE_PLAYING:
            self.draw_game()
        elif self.state == GAME_STATE_PAUSED:
            self.draw_game()
            self.draw_pause()
        elif self.state == GAME_STATE_GAME_OVER:
            self.draw_game()
            self.draw_game_over()
        elif self.state == GAME_STATE_VICTORY:
            self.draw_game()
            self.draw_victory()
    
    def draw_menu(self):
        self.screen.fill(COLOR_SKY_BLUE)
        
        # Título
        title_text = self.font_large.render("PLATFORMER", True, COLOR_WHITE)
        title_rect = title_text.get_rect(center=(WINDOW_WIDTH // 2, 100))
        self.screen.blit(title_text, title_rect)
        
        title_text2 = self.font_large.render("ADVENTURE", True, COLOR_WHITE)
        title_rect2 = title_text2.get_rect(center=(WINDOW_WIDTH // 2, 170))
        self.screen.blit(title_text2, title_rect2)
        
        # Instruções
        start_text = self.font_medium.render("Pressione ENTER para Jogar", True, COLOR_WHITE)
        start_rect = start_text.get_rect(center=(WINDOW_WIDTH // 2, 280))
        self.screen.blit(start_text, start_rect)
        
        # Controles
        controls_title = self.font_small.render("CONTROLES:", True, COLOR_WHITE)
        controls_rect = controls_title.get_rect(center=(WINDOW_WIDTH // 2, 360))
        self.screen.blit(controls_title, controls_rect)
        
        control_list = [
            "SETAS: Mover",
            "SPACE : Pular",
            "P : Pausar",
            "ESC : Menu"
        ]
        
        y_offset = 410
        for control in control_list:
            text = self.font_small.render(control, True, COLOR_WHITE)
            text_rect = text.get_rect(center=(WINDOW_WIDTH // 2, y_offset))
            self.screen.blit(text, text_rect)
            y_offset += 35
        
        # Objetivo
        objective = self.font_small.render("Objetivo: Colete moedas e chegue ao fim!", True, COLOR_YELLOW)
        objective_rect = objective.get_rect(center=(WINDOW_WIDTH // 2, 560))
        self.screen.blit(objective, objective_rect)
    
    def draw_game(self):
        if self.background:
            self.screen.blit(self.background, (0, 0))
        else:
            # Céu
            self.screen.fill(COLOR_SKY_BLUE)
        
        # Chão
        pygame.draw.rect(self.screen, COLOR_DARK_GREEN,
                        (0, WINDOW_HEIGHT - GROUND_HEIGHT, WINDOW_WIDTH, GROUND_HEIGHT))
        
        # Desenhar grama no chão
        for x in range(0, WINDOW_WIDTH, 30):
            pygame.draw.line(self.screen, (0, 180, 0),
                           (x, WINDOW_HEIGHT - GROUND_HEIGHT),
                           (x + 5, WINDOW_HEIGHT - GROUND_HEIGHT - 5), 2)
        
        # Nível
        self.level.draw(self.screen)
        
        # Jogador
        self.player.draw(self.screen)
        
        # HUD
        self.draw_hud()
    
    def draw_hud(self):        
        # Pontuação
        score_text = self.font_small.render(f"Pontos: {self.player.score}", True, COLOR_WHITE)
        # self.screen.blit(score_text, (10, 45))
        self.screen.blit(score_text, (10, 10))
        
        # Moedas
        coins_text = self.font_small.render(f"Moedas: {self.player.coins}", True, COLOR_YELLOW)
        self.screen.blit(coins_text, (WINDOW_WIDTH - 150, 10))
    
    def draw_pause(self):
        # Overlay semi-transparente
        overlay = pygame.Surface((WINDOW_WIDTH, WINDOW_HEIGHT))
        overlay.set_alpha(128)
        overlay.fill(COLOR_BLACK)
        self.screen.blit(overlay, (0, 0))
        
        # Texto de pausa
        pause_text = self.font_large.render("PAUSADO", True, COLOR_WHITE)
        pause_rect = pause_text.get_rect(center=(WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2 - 50))
        self.screen.blit(pause_text, pause_rect)
        
        continue_text = self.font_medium.render("Pressione P ou ENTER para continuar", True, COLOR_WHITE)
        continue_rect = continue_text.get_rect(center=(WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2 + 20))
        self.screen.blit(continue_text, continue_rect)
        
        menu_text = self.font_small.render("ESC para Menu", True, COLOR_WHITE)
        menu_rect = menu_text.get_rect(center=(WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2 + 70))
        self.screen.blit(menu_text, menu_rect)
    
    def draw_game_over(self):
        # Overlay semi-transparente
        overlay = pygame.Surface((WINDOW_WIDTH, WINDOW_HEIGHT))
        overlay.set_alpha(128)
        overlay.fill(COLOR_BLACK)
        self.screen.blit(overlay, (0, 0))
        
        # Texto de game over
        game_over_text = self.font_large.render("GAME OVER", True, COLOR_RED)
        game_over_rect = game_over_text.get_rect(center=(WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2 - 80))
        self.screen.blit(game_over_text, game_over_rect)
        
        score_text = self.font_medium.render(f"Pontuação: {self.player.score}", True, COLOR_WHITE)
        score_rect = score_text.get_rect(center=(WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2 - 20))
        self.screen.blit(score_text, score_rect)
        
        retry_text = self.font_small.render("Pressione ENTER para tentar novamente", True, COLOR_WHITE)
        retry_rect = retry_text.get_rect(center=(WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2 + 40))
        self.screen.blit(retry_text, retry_rect)
        
        menu_text = self.font_small.render("ESC para Menu", True, COLOR_WHITE)
        menu_rect = menu_text.get_rect(center=(WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2 + 80))
        self.screen.blit(menu_text, menu_rect)
    
    def draw_victory(self):
        # Overlay semi-transparente
        overlay = pygame.Surface((WINDOW_WIDTH, WINDOW_HEIGHT))
        overlay.set_alpha(128)
        overlay.fill(COLOR_BLACK)
        self.screen.blit(overlay, (0, 0))
        
        # Texto de vitória
        victory_text = self.font_large.render("VITÓRIA!", True, COLOR_YELLOW)
        victory_rect = victory_text.get_rect(center=(WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2 - 80))
        self.screen.blit(victory_text, victory_rect)
        
        score_text = self.font_medium.render(f"Pontuação Final: {self.player.score}", True, COLOR_WHITE)
        score_rect = score_text.get_rect(center=(WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2 - 20))
        self.screen.blit(score_text, score_rect)
        
        coins_text = self.font_medium.render(f"Moedas Coletadas: {self.player.coins}", True, COLOR_YELLOW)
        coins_rect = coins_text.get_rect(center=(WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2 + 20))
        self.screen.blit(coins_text, coins_rect)
        
        retry_text = self.font_small.render("Pressione ENTER para jogar novamente", True, COLOR_WHITE)
        retry_rect = retry_text.get_rect(center=(WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2 + 80))
        self.screen.blit(retry_text, retry_rect)
        
        menu_text = self.font_small.render("ESC para Menu", True, COLOR_WHITE)
        menu_rect = menu_text.get_rect(center=(WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2 + 120))
        self.screen.blit(menu_text, menu_rect)
