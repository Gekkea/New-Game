import pygame
from game.ui.widgets import Button

WHITE = (255, 255, 255)

def draw_menu(screen, width, height, font):
    overlay = pygame.Surface((width, height), pygame.SRCALPHA)
    overlay.fill((0, 0, 0, 220))
    screen.blit(overlay, (0, 0))

    title_font = pygame.font.SysFont("georgia", 70)

    screen.blit(title_font.render("CODEX", True, (200,170,80)), (width//2 - 120, 180))

    btn_new = Button((120, 420, width - 240, 100), "Yeni Oyun", font)
    btn_continue = Button((120, 550, width - 240, 100), "Devam", font)
    btn_save = Button((120, 680, width - 240, 100), "Kayıt", font)
    btn_exit = Button((120, 810, width - 240, 100), "Çıkış", font)

    buttons = [btn_new, btn_continue, btn_save, btn_exit]

    for b in buttons:
        b.draw(screen, b.rect.collidepoint(pygame.mouse.get_pos()))

    return buttons

def draw_save_menu(screen, width, height, selected_slot):
    overlay = pygame.Surface((width, height), pygame.SRCALPHA)
    overlay.fill((0, 0, 0, 230))
    screen.blit(overlay, (0, 0))

    font_title = pygame.font.SysFont("georgia", 60)
    font_btn = pygame.font.SysFont("arial", 30)

    screen.blit(font_title.render("Kayıt Menüsü", True, (200,170,80)), (120, 150))

    slot_buttons = []
    y = 350

    for i in range(1, 4):
        text = f"Slot {i}"
        if i == selected_slot:
            text += " (Seçili)"

        btn = Button((140, y, width - 280, 90), text, font_btn)
        btn.draw(screen, btn.rect.collidepoint(pygame.mouse.get_pos()))
        slot_buttons.append(btn)
        y += 120

    btn_save = Button((140, 750, width - 280, 90), "Kaydet", font_btn)
    btn_load = Button((140, 870, width - 280, 90), "Yükle", font_btn)
    btn_back = Button((140, 990, width - 280, 90), "Geri", font_btn)

    for b in [btn_save, btn_load, btn_back]:
        b.draw(screen, b.rect.collidepoint(pygame.mouse.get_pos()))

    return slot_buttons, btn_save, btn_load, btn_back
