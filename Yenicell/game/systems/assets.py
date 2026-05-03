import os
import pygame
from game.config import ASSETS_DIR, WIDTH, HEIGHT

BG_DIR = os.path.join(ASSETS_DIR, "bg")

_bg_cache = {}

def load_bg(filename):
    if not filename:
        return None

    if filename in _bg_cache:
        return _bg_cache[filename]

    path = os.path.join(BG_DIR, filename)

    if os.path.exists(path):
        img = pygame.image.load(path).convert()
        img = pygame.transform.scale(img, (WIDTH, HEIGHT))
        _bg_cache[filename] = img
        return img

    return None