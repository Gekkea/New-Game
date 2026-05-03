import pygame

WHITE = (255, 255, 255)
PANEL = (20, 20, 30)
BORDER = (90, 90, 110)
ACCENT = (150, 90, 255)

def draw_panel(screen, rect, alpha=210):
    surf = pygame.Surface((rect.width, rect.height), pygame.SRCALPHA)
    surf.fill((PANEL[0], PANEL[1], PANEL[2], alpha))
    screen.blit(surf, rect.topleft)
    pygame.draw.rect(screen, BORDER, rect, 2, border_radius=18)

class Button:
    def __init__(self, rect, text, font):
        self.rect = pygame.Rect(rect)
        self.text = text
        self.font = font

    def draw(self, screen, hovered=False):
        base = (35, 35, 55)
        hover = (70, 50, 120)
        border = (160, 120, 255)

        color = hover if hovered else base

        pygame.draw.rect(screen, color, self.rect, border_radius=16)
        pygame.draw.rect(screen, border, self.rect, 2, border_radius=16)

        # font güvenliği
        if self.font is None:
            return

        label = self.font.render(self.text, True, (240, 240, 255))
        screen.blit(
            label,
            (
                self.rect.x + 20,
                self.rect.y + (self.rect.height - label.get_height()) // 2
            )
        )

    def clicked(self, pos):
        return self.rect.collidepoint(pos)