from circleshape import CircleShape
from constants import *
import pygame
from shot import Shot

class Player(CircleShape):
    def __init__(self, x: float, y: float):
        super().__init__(x, y, PLAYER_RADIUS)
        self.rotation: float = 0.0
        self.shoot_timer = 0

    def triangle(self) -> list[pygame.Vector2]:
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
        a = self.position + forward * self.radius
        b = self.position - forward * self.radius - right
        c = self.position - forward * self.radius + right
        return [a, b, c]

    def draw(self, screen : pygame):
        pygame.draw.polygon(surface=screen, color="white", points=self.triangle(), width=LINE_WIDTH)

    def rotate(self, dt: float) -> float:
        return PLAYER_TURN_SPEED * dt

    def update(self, dt: float) -> None:
        keys = pygame.key.get_pressed()
        self.shoot_timer -= dt
        if keys[pygame.K_a]:
            self.rotation -= self.rotate(dt)
        if keys[pygame.K_d]:
            self.rotation += self.rotate(dt)
        if keys[pygame.K_w]:
            self.position += self.move(dt)
        if keys[pygame.K_s]:
            self.position -= self.move(dt)
        if keys[pygame.K_SPACE]:
            self.shoot()

    def move(self, dt: float):
        unit_vector = pygame.Vector2(0, 1)
        rotated_vector = unit_vector.rotate(self.rotation)
        rotated_with_speed_vector = rotated_vector * PLAYER_SPEED * dt
        return rotated_with_speed_vector

    def shoot(self):
        if self.shoot_timer > 0:
            return
        self.shoot_timer = PLAYER_SHOOT_COOLDOWN_SECONDS
        bullet = Shot(self.position.x, self.position.y)
        vector = pygame.Vector2(0, 1)
        vector = vector.rotate(self.rotation)
        bullet.velocity = vector * PLAYER_SHOOT_SPEED