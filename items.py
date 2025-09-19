from squareshape import Square
import pygame
import constants
import random

class Health_Pack(Square):
    def __init__(self,x,y, width):
        super().__init__(x,y, width)
        self.color = (0,255,0)
        self.width = width

    def draw(self, screen):
        rect = pygame.Rect(
            self.position.x - self.width // 2,  # Center the rectangle
            self.position.y - self.width // 2,
            self.width,
            self.width
        )
        pygame.draw.rect(screen, self.color, rect)

        cross_thickness = max(2, self.width // 8)
        # Horizontal line
        pygame.draw.rect(screen, (255, 255, 255), 
                        (rect.x + cross_thickness, 
                         rect.centery - cross_thickness // 2,
                         rect.width - 2 * cross_thickness, 
                         cross_thickness))
        # Vertical line  
        pygame.draw.rect(screen, (255, 255, 255),
                        (rect.centerx - cross_thickness // 2,
                         rect.y + cross_thickness,
                         cross_thickness,
                         rect.height - 2 * cross_thickness))
   
    def update(self, dt):
        self.position += self.velocity * dt
    
    def health_pack_shot(self, player):
        if player.health < 150:
            player.health += 10
        self.kill()

class Health_pack_spawn:
    def __init__(self):
        self.spawn_timer = 0
        self.spawn_interval = 15.0

    def update(self, dt):
        self.spawn_timer += dt
        if self.spawn_timer >= self.spawn_interval:
            self.spawn_health_pack()
            self.spawn_timer = 0
        
    def spawn_health_pack(self):

        x = random.randint(50, constants.SCREEN_WIDTH - 50)
        y = random.randint(50, constants.SCREEN_HEIGHT - 50)
    
        health_pack = Health_Pack(x,y, 25)
        health_pack.velocity = pygame.Vector2(
            random.uniform(-20, 20),
            random.uniform(-20, 20)
        )
    
