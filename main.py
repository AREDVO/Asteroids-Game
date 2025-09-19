import sys
import pygame
from constants import *
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Bullet
from game_elements import *
from items import Health_Pack, Health_pack_spawn

def main():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()

    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    health_packs = pygame.sprite.Group()

    Asteroid.containers = (asteroids, updatable, drawable)
    Bullet.containers = (shots, updatable, drawable)
    AsteroidField.containers = updatable
    Health_Pack.containers = (health_packs, updatable, drawable)
    asteroid_field = AsteroidField()

    Player.containers = (updatable, drawable)

    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)

    dt = 0
    score_card = Score()
    health_card = Health_card()
  
    health_spawner = Health_pack_spawn()
    
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

        updatable.update(dt)
        health_spawner.update(dt)
        health_card.update(player, screen)

        for asteroid in asteroids:
            if asteroid.collides_with(player):
                player.take_damage()

        for shot in shots:
            for asteroid in asteroids:
                if shot.collides_with(asteroid):
                    shot.kill()
                    asteroid.split()
                    score_card.update_score(asteroid)
        
            for health_object in health_packs:
                if shot.collides_with(health_object):
                    shot.kill()
                    health_object.health_pack_shot(player)
            

        screen.fill("black")

        for obj in drawable:
            obj.draw(screen)
        
        score_card.draw_score(screen)        
        health_card.draw_health(screen, player)


        pygame.display.flip()

        # limit the framerate to 60 FPS
        dt = clock.tick(60) / 1000


if __name__ == "__main__":
    main()
