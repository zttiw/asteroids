import pygame
import constants
from circleshape import CircleShape

class Shot(CircleShape):
    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)
        self.x = x
        self.y = y
        self.radius = radius

    def draw(self, screen):
        pygame.draw.circle(surface=screen, color='white', center=(self.position.x, self.position.y), radius=self.radius, width=constants.LINE_WIDTH)


    def update(self, dt: float) -> None:
        self.position += self.velocity * dt
