import random

import pygame
from circleshape import CircleShape
from constants import ASTEROID_MIN_RADIUS, LINE_WIDTH
from logger import log_event


class Asteroid(CircleShape):
    def __init__(self, x, y, radius, velocity=None):
        super().__init__(x, y, radius)
        if velocity:
            self.velocity = velocity

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt):
        self.position += self.velocity * dt
    
    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        log_event("asteroid_split")
        vel1 = self.velocity.rotate(random.uniform(20, 50))
        vel2 = self.velocity.rotate(-random.uniform(20, 50))

        radius = self.radius - ASTEROID_MIN_RADIUS

        Asteroid(self.position[0], self.position[1], radius, vel1)
        Asteroid(self.position[0], self.position[1], radius, vel2)



