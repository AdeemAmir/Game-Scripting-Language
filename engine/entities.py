import pygame
import math
from engine.assets import load_image

class Player:
    def __init__(self, x, y, health, speed):
        self.x = x
        self.y = y
        self.health = health
        self.speed = speed
        self.size = 40
        self.original_image = load_image("assets/player.png", (40, 40))
        if not self.original_image:
            # Fallback surface if image missing
            self.original_image = pygame.Surface((40, 40))
            self.original_image.fill((0, 255, 0))
        
        self.image = self.original_image
        self.angle = 0

    def rect(self):
        return pygame.Rect(self.x, self.y, self.size, self.size)

    def set_rotation(self, dx, dy):
        """Calculate angle based on shooting direction"""
        if dx == 0 and dy == 0:
            return
        
        # Calculate angle in degrees
        # (0, -1) is UP (0 deg), (1, 0) is RIGHT (-90 deg in pygame usually)
        # We use atan2. 
        self.angle = math.degrees(math.atan2(-dy, dx)) - 90

    def draw(self, screen):
        # Rotate image
        rotated_image = pygame.transform.rotate(self.original_image, self.angle)
        new_rect = rotated_image.get_rect(center=self.rect().center)
        
        screen.blit(rotated_image, new_rect.topleft)


class Enemy:
    def __init__(self, x, y, health, speed):
        self.x = x
        self.y = y
        self.health = health
        self.speed = speed
        self.size = 35
        self.image = load_image("assets/enemy.png", (35, 35))

    def rect(self):
        return pygame.Rect(self.x, self.y, self.size, self.size)

    def draw(self, screen):
        if self.image:
            screen.blit(self.image, (self.x, self.y))
        else:
            pygame.draw.rect(screen, (255,0,0), self.rect())


class Bullet:
    def __init__(self, x, y, dx, dy):
        self.x = x
        self.y = y
        self.dx = dx
        self.dy = dy
        self.speed = 10

    def move(self):
        self.x += self.dx * self.speed
        self.y += self.dy * self.speed

    def rect(self):
        return pygame.Rect(self.x, self.y, 8, 8)

    def draw(self, screen):
        pygame.draw.circle(screen, (255,255,0),
                           (int(self.x), int(self.y)), 4)