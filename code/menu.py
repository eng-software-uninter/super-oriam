"""
Classe do Menu Principal
"""
import pygame
from code.const import (
    WINDOW_WIDTH, WINDOW_HEIGHT, COLOR_SKY_BLUE, COLOR_WHITE,
    COLOR_YELLOW, COLOR_RED, COLOR_BLUE, COLOR_GREEN
)


class Menu:
    """Classe que gerencia o menu principal"""
    
    def __init__(self, screen):
        self.screen = screen
        
        # Fontes
        self.font_large = pygame.font.Font(None, 72)
        self.font_medium = pygame.font.Font(None, 48)
        self.font_small = pygame.font.Font(None, 36)
        self.font_creator = pygame.font.Font(None, 24)
        
        # Opções do menu
        self.options = ["Iniciar", "Controles", "Sair"]
        self.selected_option = 0  # Índice da opção selecionada
        
        # Estado do menu
        self.showing_controls = False  # Se está mostrando tela de controles
    
    def handle_event(self, event):
        if event.type == pygame.KEYDOWN:
            # Se está mostrando controles, voltar ao menu principal
            if self.showing_controls:
                if event.key == pygame.K_ESCAPE or event.key == pygame.K_RETURN:
                    self.showing_controls = False
                return None
            
            # Navegação no menu
            if event.key == pygame.K_UP:
                self.selected_option = (self.selected_option - 1) % len(self.options)
            elif event.key == pygame.K_DOWN:
                self.selected_option = (self.selected_option + 1) % len(self.options)
            elif event.key == pygame.K_RETURN or event.key == pygame.K_SPACE:
                # Executar ação da opção selecionada
                if self.selected_option == 0:  # Iniciar
                    return 'start'
                elif self.selected_option == 1:  # Controles
                    self.showing_controls = True
                elif self.selected_option == 2:  # Sair
                    return 'quit'
            elif event.key == pygame.K_ESCAPE:
                return 'quit'
        
        return None
    
    def draw(self):
        """Desenha o menu principal"""
        if self.showing_controls:
            self.draw_controls_screen()
        else:
            self.draw_main_menu()
    
    def draw_main_menu(self):
        self.screen.fill(COLOR_SKY_BLUE)
        
        # Criador
        creator_text = self.font_creator.render("Created by Felipe Valério de Siqueira", True, COLOR_WHITE)
        title_rect = creator_text.get_rect(center=(WINDOW_WIDTH // 2, 30))
        self.screen.blit(creator_text, title_rect)

        # Curso
        curso_text = self.font_creator.render("UNINTER - Engenharia de Software", True, COLOR_WHITE)
        title_rect = curso_text.get_rect(center=(WINDOW_WIDTH // 2, 50))
        self.screen.blit(curso_text, title_rect)

        # RU
        ru_text = self.font_creator.render("RU: 5232600", True, COLOR_WHITE)
        title_rect = ru_text.get_rect(center=(WINDOW_WIDTH // 2, 70))
        self.screen.blit(ru_text, title_rect)

        # Titulo
        title_text = self.font_large.render("SUPER", True, COLOR_WHITE)
        title_rect = title_text.get_rect(center=(WINDOW_WIDTH // 2, 150))
        self.screen.blit(title_text, title_rect)
        
        title_text2 = self.font_large.render("OIRAM", True, COLOR_WHITE)
        title_rect2 = title_text2.get_rect(center=(WINDOW_WIDTH // 2, 200))
        self.screen.blit(title_text2, title_rect2)
        
        y_offset = 300
        for i, option in enumerate(self.options):
            # Cor da opção (amarela se selecionada, branca caso contrário)
            if i == self.selected_option:
                color = COLOR_YELLOW
            else:
                color = COLOR_WHITE
            
            # Desenhar texto da opção
            option_text = self.font_medium.render(option, True, color)
            option_rect = option_text.get_rect(center=(WINDOW_WIDTH // 2, y_offset))
            self.screen.blit(option_text, option_rect)
            
            y_offset += 50
        
        # Instruções na parte inferior
        instruction_text = self.font_small.render("Use SETAS para navegar | ENTER para selecionar", True, COLOR_WHITE)
        instruction_rect = instruction_text.get_rect(center=(WINDOW_WIDTH // 2, 520))
        self.screen.blit(instruction_text, instruction_rect)
        
        # Objetivo
        objective = self.font_small.render("Colete moedas para vencer!", True, COLOR_BLUE)
        objective_rect = objective.get_rect(center=(WINDOW_WIDTH // 2, 570))
        self.screen.blit(objective, objective_rect)
        
        # Desenhar exemplo de personagens
        self.draw_characters()
    
    def draw_controls_screen(self):
        """Desenha a tela de controles"""
        self.screen.fill(COLOR_SKY_BLUE)
        
        # Título
        title_text = self.font_large.render("CONTROLES", True, COLOR_WHITE)
        title_rect = title_text.get_rect(center=(WINDOW_WIDTH // 2, 80))
        self.screen.blit(title_text, title_rect)
        
        # Lista de controles
        controls = [
            ("SETAS", "Mover o personagem"),
            ("SPACE", "Pular"),
            ("P", "Pausar o jogo"),
            ("ESC", "Voltar ao menu"),
        ]
        
        y_offset = 200
        for key, description in controls:
            # Desenhar tecla
            key_text = self.font_medium.render(key, True, COLOR_YELLOW)
            key_rect = key_text.get_rect(center=(WINDOW_WIDTH // 2 - 150, y_offset))
            self.screen.blit(key_text, key_rect)
            
            # Desenhar separador
            separator = self.font_medium.render(":", True, COLOR_WHITE)
            separator_rect = separator.get_rect(center=(WINDOW_WIDTH // 2, y_offset))
            self.screen.blit(separator, separator_rect)
            
            # Desenhar descrição
            desc_text = self.font_small.render(description, True, COLOR_WHITE)
            desc_rect = desc_text.get_rect(midleft=(WINDOW_WIDTH // 2 + 30, y_offset))
            self.screen.blit(desc_text, desc_rect)
            
            y_offset += 50
        
        # Objetivo do jogo
        objective_title = self.font_medium.render("OBJETIVO:", True, COLOR_YELLOW)
        objective_title_rect = objective_title.get_rect(center=(WINDOW_WIDTH // 2, y_offset + 30))
        self.screen.blit(objective_title, objective_title_rect)
        
        objective_text = self.font_small.render("Colete todas as moedas!", True, COLOR_WHITE)
        objective_rect = objective_text.get_rect(center=(WINDOW_WIDTH // 2, y_offset + 70))
        self.screen.blit(objective_text, objective_rect)
        
        # Instruções para voltar
        back_text = self.font_small.render("Pressione ESC ou ENTER para voltar", True, COLOR_BLUE)
        back_rect = back_text.get_rect(center=(WINDOW_WIDTH // 2, WINDOW_HEIGHT - 40))
        self.screen.blit(back_text, back_rect)
    
    def draw_characters(self):
        """Desenha exemplos dos personagens no menu usando as imagens reais"""
        
        # Jogador
        player_img = pygame.image.load("assets/player.png")
        player_img = pygame.transform.scale(player_img, (60, 75))
        self.screen.blit(player_img, (40, 240))
        
        player_label = self.font_small.render("Oiram", True, COLOR_WHITE)
        self.screen.blit(player_label, (40, 320))
        
        # Inimigo 1
        enemy1_img = pygame.image.load("assets/enemy1.png")
        enemy1_img = pygame.transform.scale(enemy1_img, (50, 50))
        self.screen.blit(enemy1_img, (720, 250))
        
        enemy_label = self.font_small.render("Inimigo", True, COLOR_WHITE)
        self.screen.blit(enemy_label, (680, 310))
        
        # Inimigo 2
        enemy2_img = pygame.image.load("assets/enemy2.png")
        enemy2_img = pygame.transform.scale(enemy2_img, (50, 50))
        self.screen.blit(enemy2_img, (680, 250))