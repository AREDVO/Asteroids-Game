import pygame
import constants
from asteroid import *

class Score:
    def __init__(self):
        self.score = 0
        self.font = pygame.font.Font(None, 36)

    def update_score(self, asteroid):
        self.score += asteroid.point_value

    def draw_score(self, screen):
        score_text = self.font.render(f"Score: {self.score}", True, constants.WHITE)
        screen.blit(score_text, (10,10))

