import pygame
import math


# Base class for game objects
class CircleShape(pygame.sprite.Sprite):
    def __init__(self, x, y, radius):
        if hasattr(self, "containers"):
            super().__init__(self.containers)
        else:
            super().__init__()
        self.position = pygame.Vector2(x, y)
        self.velocity = pygame.Vector2(0, 0)
        self.radius = radius

    def draw(self, screen):
        # must override
        pass

    def update(self, dt):
        # must override
        pass

    def collides_with(self, other):
        if hasattr(other, 'radius'):
            return self.position.distance_to(other.position) <= self.radius + other.radius
        
        if hasattr(other, 'width'):
            return self._circle_square_collision(other)
        
        return False
    
    def _circle_square_collision(self, square):
        """Check collision between this circle and a square"""
        half_width = square.width / 2
        
        # Find the closest point on the square to the circle's center
        closest_x = max(square.position.x - half_width, 
                       min(self.position.x, square.position.x + half_width))
        closest_y = max(square.position.y - half_width, 
                       min(self.position.y, square.position.y + half_width))
        
        # Calculate distance from circle center to closest point on square
        distance_x = self.position.x - closest_x
        distance_y = self.position.y - closest_y
        distance = math.sqrt(distance_x * distance_x + distance_y * distance_y)
        
        # Collision occurs if distance is less than circle's radius
        return distance <= self.radius