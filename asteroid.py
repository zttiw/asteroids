from circleshape import CircleShape
import pygame
import constants
from logger import log_event
import random

class Asteroid(CircleShape):
    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)
        self.x = x
        self.y = y
        self.radius = radius

    def draw(self, screen):
        pygame.draw.circle(surface=screen, color='white', center=(self.position.x, self.position.y), radius=self.radius, width=constants.LINE_WIDTH)


    def update(self, dt: float) -> None:
        self.position += self.velocity * dt
        

    def split(self):
        self.kill()
        if self.radius <= constants.ASTEROID_MIN_RADIUS:
            return
        else:
            log_event("asteroid_split")
            angle = random.uniform(20, 50)
            first = self.velocity.rotate(angle)
            second = self.velocity.rotate(-angle)
            new_radius = self.radius - constants.ASTEROID_MIN_RADIUS
            
            first_split = Asteroid(self.position.x, self.position.y, new_radius)
            second_split = Asteroid(self.position.x, self.position.y, new_radius)

            first_split.velocity = first * 1.2
            second_split.velocity = second * 1.2