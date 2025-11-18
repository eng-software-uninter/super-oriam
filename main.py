import pygame
import sys
from code.game import Game
from code.const import WINDOW_WIDTH, WINDOW_HEIGHT, GAME_TITLE, FPS


def main():
    """Função principal do jogo"""
    pygame.init()
    pygame.mixer.init()
    
    # Configuração da janela
    screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
    pygame.display.set_caption(GAME_TITLE)

    icon = pygame.image.load("assets/player.png")
    pygame.display.set_icon(icon)
    
    # Clock para controle de FPS
    clock = pygame.time.Clock()
    
    # Instância do jogo
    game = Game(screen)
    
    # Loop principal
    running = True
    while running:
        # Processa eventos
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            game.handle_event(event)
        
        # Atualiza o jogo
        game.update()
        
        # Desenha na tela
        game.draw()
        
        # Atualiza a tela
        pygame.display.flip()
        
        # Controla FPS
        clock.tick(FPS)
    
    pygame.quit()
    sys.exit()


if __name__ == "__main__":
    main()
