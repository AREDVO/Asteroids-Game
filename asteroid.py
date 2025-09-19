import pygame
from circleshape import CircleShape
import constants
import random


class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)
        self.point_value = 1
        self.health_asteroid = False
        self.color = random.choice(constants.ASTEROID_COLORS)

    def draw(self, screen):
        pygame.draw.circle(screen, self.color, self.position, self.radius, 2)

    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        self.kill()
        if self.radius <= constants.ASTEROID_MIN_RADIUS:
            self.point_value = 2
            return
        else:
            new_angle = random.uniform(20,50)
            new_radius = self.radius - constants.ASTEROID_MIN_RADIUS

            asteroid_1 = Asteroid(self.position.x,self.position.y,new_radius)
            asteroid_2 = Asteroid(self.position.x,self.position.y,new_radius)
            asteroid_1.velocity = pygame.math.Vector2.rotate(self.velocity, new_angle) * 1.2
            asteroid_2.velocity = pygame.math.Vector2.rotate(self.velocity, -new_angle) * 1.2