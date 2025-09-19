import pygame
import constants
from asteroid import *
import player

class Score:
    def __init__(self):
        self.score = 0
        self.font = pygame.font.Font(None, 36)

    def update_score(self, asteroid):
        self.score += asteroid.point_value

    def draw_score(self, screen):
        score_text = self.font.render(f"Score: {self.score}", True, constants.WHITE)
        screen.blit(score_text, (10,10))

class Health_card(Score):
    def __init__(self):
        self.font = pygame.font.Font(None, 36)
        self.colour = constants.WHITE
    
    def draw_health(self, screen, player):
        health_text = self.font.render(f"Health: {player.health}", True, self.colour)
        screen.blit(health_text, (10, 40))
    
    def update(self, player, screen):
        if player.health > 100:
            self.colour = constants.CYAN
        elif player.health <= 20:
            self.colour = constants.RED
        else:
            self.colour = constants.WHITE




