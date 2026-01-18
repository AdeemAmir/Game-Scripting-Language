import pygame
import os

def load_image(path, size=None):
    if os.path.exists(path):
        img = pygame.image.load(path)
        if size:
            img = pygame.transform.scale(img, size)
        return img
    return None
