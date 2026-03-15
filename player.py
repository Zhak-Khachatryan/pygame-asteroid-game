import pygame
from circleshape import CircleShape
from constants import (
    LINE_WIDTH,
    PLAYER_RADIUS,
    PLAYER_SHOOT_COOLDOWNN_SECONDS,
    PLAYER_SHOOT_SPEED,
    PLAYER_SPEED,
    PLAYER_TURN_SPEED,
)
from shot import Shot


class Player(CircleShape):
    def __init__(self, x, y):
        super().__init__(x, y, PLAYER_RADIUS)
        self.rotation = 0
        self.cooldown = 0

    # in the Player class
    def triangle(self):
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
        a = self.position + forward * self.radius
        b = self.position - forward * self.radius - right
        c = self.position - forward * self.radius + right
        return [a, b, c]

    def draw(self, screen, color="white"):
        points = self.triangle()
        width = LINE_WIDTH
        pygame.draw.polygon(screen, color, points, width)

    def rotate(self, dt, key):
        if key == "d":
            self.rotation += dt * PLAYER_TURN_SPEED
        if key == "a":
            self.rotation -= dt * PLAYER_TURN_SPEED

    def move(self, dt, key):
        unit_vector = pygame.Vector2(0, 1)
        rotated_vector = unit_vector.rotate(self.rotation)
        rotated_with_speed_vector = rotated_vector * PLAYER_SPEED * dt
        if key == "w":
            self.position += rotated_with_speed_vector
        if key == "s":
            self.position -= rotated_with_speed_vector
    
    def shoot(self):
        if self.cooldown > 0:
            return
        unit_vector = pygame.Vector2(0, 1)
        rotated_vector = unit_vector.rotate(self.rotation)
        rotated_with_speed_vector = rotated_vector * PLAYER_SHOOT_SPEED
        Shot(self.position[0], self.position[1], rotated_with_speed_vector)
        self.cooldown = PLAYER_SHOOT_COOLDOWNN_SECONDS

    def update(self, dt):
        keys = pygame.key.get_pressed()

        if keys[pygame.K_a]:
            self.rotate(dt, "a")
        if keys[pygame.K_d]:
            self.rotate(dt, "d")
        if keys[pygame.K_w]:
            self.move(dt, "w")
        if keys[pygame.K_s]:
            self.move(dt, "s")
        if keys[pygame.K_SPACE]:
            self.shoot()
