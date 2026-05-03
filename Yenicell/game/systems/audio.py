import os
import pygame
from game.config import ASSETS_DIR

MUSIC_DIR = os.path.join(ASSETS_DIR, "music")
SFX_DIR = os.path.join(ASSETS_DIR, "sfx")

_music_now = None
_sfx_cache = {}

def play_music(filename, volume=0.6):
    global _music_now

    if not filename:
        return

    if filename == _music_now:
        return

    path = os.path.join(MUSIC_DIR, filename)
    if os.path.exists(path):
        pygame.mixer.music.load(path)
        pygame.mixer.music.set_volume(volume)
        pygame.mixer.music.play(-1)
        _music_now = filename

def load_sfx(filename):
    if filename in _sfx_cache:
        return _sfx_cache[filename]

    path = os.path.join(SFX_DIR, filename)
    if os.path.exists(path):
        _sfx_cache[filename] = pygame.mixer.Sound(path)
        return _sfx_cache[filename]

    return None