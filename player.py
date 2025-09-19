import pygame
from constants import *
from circleshape import CircleShape
from shot import Bullet
import sys


class Player(CircleShape):
    def __init__(self, x, y):
        super().__init__(x, y, PLAYER_RADIUS)
        self.rotation = 0
        self.timer = 0
        self.health = 100
        self.start_health = 100
        self.max_health = 150
        self.color = WHITE

        #invulnerability variables
        self.invulnerable = False
        self.invul_timer = 0
        self.invul_duration = 2000
        self.flash_timer = 0
        self.flash_interval = 100

    def draw(self, screen):
        if not self.invulnerable or (pygame.time.get_ticks() - self.invul_timer) % (self.flash_interval * 2) < self.flash_interval:
            pygame.draw.polygon(screen, self.color , self.triangle(), 2)

    def triangle(self):
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
        a = self.position + forward * self.radius
        b = self.position - forward * self.radius - right
        c = self.position - forward * self.radius + right
        return [a, b, c]

    def update(self, dt):
        keys = pygame.key.get_pressed()
        self.timer -= dt

        current_time = pygame.time.get_ticks()
        if self.invulnerable:
            if current_time - self.invul_timer >= self.invul_duration:
                self.invulnerable = False
            else:
                if (current_time - self.invul_timer) % (self.flash_interval * 2) < self.flash_interval:
                    self.color = self.color
                else:
                    self.colour = (100,100,100)

        if keys[pygame.K_w]:
            self.move(dt)
        if keys[pygame.K_s]:
            self.move(-dt * 0.5)
        if keys[pygame.K_a]:
            self.rotate(-dt)
        if keys[pygame.K_d]:
            self.rotate(dt)
        if keys[pygame.K_SPACE]:
            if self.timer > 0:
                pass
            else:
                self.shoot()
                self.timer = PLAYER_SHOOT_COOLDOWN

    def shoot(self):
        shot = Bullet(self.position.x, self.position.y)
        shot.velocity = pygame.Vector2(0, 1).rotate(self.rotation) * PLAYER_SHOOT_SPEED

    def rotate(self, dt):
        self.rotation += PLAYER_TURN_SPEED * dt

    def move(self, dt):
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        self.position += forward * PLAYER_SPEED * dt

    def take_damage(self):
        if not self.invulnerable:
            self.health -= 20
            self.update_color()
            self.start_invulerable()

        if self.health <= 0:
            sys.exit()

    def update_color(self):
        health_ratio = (self.health / self.start_health)
        self.color = (
            int(self.color[0] ),
            int(self.color[1]),
            int(self.color[2]* health_ratio)
        )

        if self.health <= 20:
            self.color = RED

    def start_invulerable(self):
        self.invulnerable = True
        self.invul_timer = pygame.time.get_ticks()

    def heal(self):
        self.health += 5
        self.health = min(self.health, self.start_health)