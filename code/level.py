"""
Classe de nível
"""
import pygame
from code.platform import Platform
from code.enemy import Enemy
from code.coin import Coin
from code.const import WINDOW_HEIGHT, GROUND_HEIGHT, ENEMY_HEIGHT, ENEMY_WIDTH


class Level:
    """Classe que representa um nível do jogo"""
    
    def __init__(self, level_number=1):
        self.level_number = level_number
        self.platforms = pygame.sprite.Group()
        self.enemies = pygame.sprite.Group()
        self.coins = pygame.sprite.Group()
        
        # Criar nível baseado no número
        self.create_level(level_number)

        try:
            self.kill_sound = pygame.mixer.Sound("assets/kill.wav")
            self.kill_sound.set_volume(0.4)  # Volume de 40%
        except:
            self.kill_sound = None
            print("Aviso: Som de kill não encontrado")
    
    def create_level(self, level_number):
        """Cria as plataformas, inimigos e moedas do nível"""
        if level_number == 1:
            self.create_level_1()
    
    def create_level_1(self):
        # ground_y = WINDOW_HEIGHT - GROUND_HEIGHT

        # self.add_platform(0, 150, 150)
        # self.add_enemy(0, 150 - ENEMY_HEIGHT, 150)
        
        self.add_platform(130, 450, 150)
        self.add_enemy(130, 410, 150)    
        
        self.add_platform(0, 150, 150)
        self.add_enemy(0, 110, 150)
        self.add_coin(102, 120)

        self.add_platform(400, 210, 150)
        self.add_enemy(400, 170, 150)    

        self.add_platform(90, 260, 180) 
        self.add_enemy(90, 220, 180)     
        
        self.add_platform(600, 110, 150)
        self.add_enemy(600, 70, 150)

        self.add_platform(340, 350, 100)

        self.add_coin(242, 422)
        self.add_coin(392, 322)
        self.add_coin(512, 182)
        self.add_coin(712, 82)
        
        self.add_coin(212, 222)
    
    def add_platform(self, x, y, width):
        """Adiciona uma plataforma ao nível"""
        platform = Platform(x, y, width)
        self.platforms.add(platform)
    
    def add_enemy(self, x, y, move_range):
        """Adiciona um inimigo ao nível"""
        enemy = Enemy(x, y, move_range)
        self.enemies.add(enemy)
    
    def add_coin(self, x, y):
        """Adiciona uma moeda ao nível"""
        coin = Coin(x, y)
        self.coins.add(coin)
    
    def update(self):
        """Atualiza todos os elementos do nível"""
        self.platforms.update()
        self.enemies.update()
        self.coins.update()
    
    def draw(self, screen):
        """Desenha todos os elementos do nível"""
        self.platforms.draw(screen)
        self.enemies.draw(screen)
        self.coins.draw(screen)
    
    def check_coin_collision(self, player):
        """Verifica colisão do jogador com moedas"""
        collected_coins = pygame.sprite.spritecollide(player, self.coins, True)
        for coin in collected_coins:
            player.collect_coin(coin.value)
    
    def check_enemy_collision(self, player):
        """Verifica colisão do jogador com inimigos"""
        # Verifica se o jogador pulou em cima do inimigo
        for enemy in self.enemies:
            if player.rect.colliderect(enemy.rect):
                # Se o jogador está caindo e acertou a parte superior do inimigo
                if player.velocity_y > 0 and player.rect.bottom <= enemy.rect.centery:
                    enemy.kill()
                    player.velocity_y = -10  # Pequeno pulo após matar inimigo
                    player.score += 50
                    if self.kill_sound:
                        self.kill_sound.play()
                else:
                    # Jogador foi atingido
                    return True
        return False
    
    def check_victory(self, player):
        """Verifica se o jogador alcançou o objetivo"""
        # O objetivo é coletar todas as moedas
        if len(self.coins) == 0:  # Todas as moedas foram coletadas
            return True
        return False
