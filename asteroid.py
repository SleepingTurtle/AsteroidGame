import pygame
import random

from circleshape import CircleShape

from logger import log_event
from constants import ASTEROID_MIN_RADIUS
class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, 2)

    def update(self, dt):
        self.position += (self.velocity * dt)

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        else:
            log_event("asteroid_split")
            random_angle = random.uniform(20,50)
            positive_vector = self.velocity.rotate(random_angle)
            negative_vector = self.velocity.rotate(-random_angle)
            new_radius = self.radius - ASTEROID_MIN_RADIUS
            Asteroid1 = Asteroid(self.position.x, self.position.y, new_radius)
            Asteroid2 = Asteroid(self.position.x, self.position.y, new_radius)
            Asteroid1.velocity = positive_vector * 1.2
            Asteroid2.velocity = negative_vector * 1.2