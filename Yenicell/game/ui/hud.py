import pygame

BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
GOLD = (200, 170, 80)

def draw_hud(screen, state, width, font):
    pygame.draw.rect(screen, (0, 0, 0), (0, 0, width, 150))

    WHITE = (255, 255, 255)

    loc_font = pygame.font.SysFont("georgia", 50)

    loc = loc_font.render(state["location"], True, (200, 170, 80))
    screen.blit(loc, (20, 15))

    s = state["stats"]
    text = f"HP {s['hp']}/{s['max_hp']}  ALTIN {s['gold']}  İTİBAR {s['reputation']}"

    screen.blit(font.render(text, True, WHITE), (20, 95))