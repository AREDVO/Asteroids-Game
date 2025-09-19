import pygame

class Square(pygame.sprite.Sprite):
    def __init__(self, x, y, width):
        pygame.sprite.Sprite.__init__(self)
        if hasattr(self, "containers"):
            super().__init__(self.containers)
        else:
            super().__init__()
        self.position = pygame.Vector2(x, y)
        self.velocity = pygame.Vector2(0, 0)
        self.width = width

    def draw(self, screen):
        # must override
        pass

    def update(self, dt):
        # must override
        pass

    def collides_with(self, other):
        if hasattr(other, 'width'):
            half_width_self = self.width / 2
            half_width_other = other.width / 2

            return (abs(self.position.x - other.position.x) < half_width_self + half_width_other and
                abs(self.position.y - other.position.y) < half_width_self + half_width_other)
        
        elif hasattr(other, 'radius'):
            return self._square_circle_collision(other)
    
    def _square_circle_collision(self, circle):
        half_width = self.width / 2
        
        # Find closest point on square to circle center
        closest_x = max(self.position.x - half_width, 
                       min(circle.position.x, self.position.x + half_width))
        closest_y = max(self.position.y - half_width, 
                       min(circle.position.y, self.position.y + half_width))
        
        # Calculate distance from circle center to closest point
        distance = pygame.Vector2(closest_x - circle.position.x, 
                                 closest_y - circle.position.y).length()
        
        return distance <= circle.radius