import pygame
from game.ui.widgets import Button, draw_panel

WHITE = (255, 255, 255)

def draw_list_screen(screen, width, height, title, lines):
    overlay = pygame.Surface((width, height), pygame.SRCALPHA)
    overlay.fill((0, 0, 0, 200))
    screen.blit(overlay, (0, 0))

    font_title = pygame.font.SysFont("georgia", 50)
    font_small = pygame.font.SysFont("arial", 26)

    screen.blit(font_title.render(title, True, (200,170,80)), (50, 100))

    box = pygame.Rect(50, 250, width-100, 800)
    draw_panel(screen, box)

    y = box.y + 20
    for l in lines[:30]:
        screen.blit(font_small.render(str(l), True, WHITE), (box.x+20, y))
        y += 35

    back = Button((150, 1100, width-300, 80), "Geri", font_small)
    back.draw(screen, back.rect.collidepoint(pygame.mouse.get_pos()))

    return back