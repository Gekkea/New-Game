import pygame
import textwrap

from game.config import FPS
from game.state import fresh_state
from game.story_loader import load_story

from game.systems.conditions import check_condition
from game.systems.effects import apply_effects
from game.systems.save import autosave, load_autosave, save_slot, load_slot
from game.systems.assets import load_bg
from game.systems.audio import play_music, load_sfx
from game.systems.battle import BattleSystem

from game.ui.widgets import Button, draw_panel
from game.ui.hud import draw_hud
from game.ui.menu import draw_menu, draw_save_menu
from game.ui.screens import draw_list_screen


def run_game():
    pygame.init()
    pygame.mixer.init()

    # FULL SAFE FONTS
    font_big = pygame.font.SysFont("arial", 34)
    font_mid = pygame.font.SysFont("arial", 26)
    font_small = pygame.font.SysFont("arial", 22)

    WHITE = (255, 255, 255)

    screen_info = pygame.display.Info()
    WIDTH, HEIGHT = screen_info.current_w, screen_info.current_h
    screen = pygame.display.set_mode((WIDTH, HEIGHT), pygame.RESIZABLE)

    pygame.display.set_caption("Codex Adventure")
    clock = pygame.time.Clock()

    story = load_story()
    state = fresh_state()

    settings = {
        "music_volume": 0.6,
        "sfx_volume": 0.7,
        "text_speed": 2,
        "skip_typing_on_click": True
    }

    battle = BattleSystem()
    sfx_click = load_sfx("click.wav")

    bg = None
    typing = 0
    done = False

    menu_mode = "main"
    selected_slot = 1

    def reset():
        nonlocal typing, done
        typing = 0
        done = False

    def change(scene):
        nonlocal bg, typing, done
        state["scene"] = scene

        if scene in story:
            d = story[scene]
            state["location"] = d.get("location", state["location"])
            bg = load_bg(d.get("bg"))
            play_music(d.get("music"), settings["music_volume"])

        autosave(state)
        reset()

    def new_game():
        nonlocal state
        state = fresh_state()
        change("intro")

    state["scene"] = "menu"

    running = True
    while running:
        clock.tick(FPS)

        if bg:
            screen.blit(bg, (0, 0))
        else:
            screen.fill((10, 10, 18))

        # ================= MENU =================
        if state["scene"] == "menu":
            if menu_mode == "main":
                buttons = draw_menu(screen, WIDTH, HEIGHT, font_mid)

                pygame.display.flip()

                for e in pygame.event.get():
                    if e.type == pygame.QUIT:
                        running = False

                    if e.type == pygame.MOUSEBUTTONDOWN:
                        pos = pygame.mouse.get_pos()

                        if sfx_click:
                            sfx_click.play()

                        if buttons[0].clicked(pos):
                            new_game()

                        elif buttons[1].clicked(pos):
                            loaded = load_autosave()
                            if loaded:
                                state = loaded
                                change(state["scene"])
                            else:
                                new_game()

                        elif buttons[2].clicked(pos):
                            menu_mode = "save"

                        elif buttons[3].clicked(pos):
                            running = False

                continue

            elif menu_mode == "save":
                slot_buttons, b_save, b_load, b_back = draw_save_menu(
                    screen, WIDTH, HEIGHT, selected_slot, font_mid
                )

                pygame.display.flip()

                for e in pygame.event.get():
                    if e.type == pygame.QUIT:
                        running = False

                    if e.type == pygame.MOUSEBUTTONDOWN:
                        pos = pygame.mouse.get_pos()

                        for i, b in enumerate(slot_buttons):
                            if b.clicked(pos):
                                selected_slot = i + 1

                        if b_save.clicked(pos):
                            save_slot(state, selected_slot)

                        if b_load.clicked(pos):
                            loaded = load_slot(selected_slot)
                            if loaded:
                                state = loaded
                                change(state["scene"])

                        if b_back.clicked(pos):
                            menu_mode = "main"

                continue

        # ================= HUD =================
        draw_hud(screen, state, WIDTH, font_small)

        # quick buttons
        btn_menu = Button((WIDTH-190, 170, 170, 60), "MENÜ", font_small)
        btn_inv = Button((WIDTH-190, 240, 170, 60), "ENV", font_small)
        btn_q = Button((WIDTH-190, 310, 170, 60), "GÖREV", font_small)
        btn_log = Button((WIDTH-190, 380, 170, 60), "LOG", font_small)

        for b in [btn_menu, btn_inv, btn_q, btn_log]:
            b.draw(screen, b.rect.collidepoint(pygame.mouse.get_pos()))

        # ================= SCREENS =================
        if state["scene"] in ["__inventory__", "__quests__", "__log__"]:
            title = state["scene"].replace("__","").upper()
            lines = state.get(title.lower(), [])

            back = draw_list_screen(screen, WIDTH, HEIGHT, title, lines, font_mid)

            pygame.display.flip()

            for e in pygame.event.get():
                if e.type == pygame.QUIT:
                    running = False
                if e.type == pygame.MOUSEBUTTONDOWN:
                    if back.clicked(pygame.mouse.get_pos()):
                        change("map")
            continue

        # ================= BATTLE =================
        scene = story.get(state["scene"])

        if scene and scene.get("special") == "battle":
            enemy = scene["enemy"]

            if not battle.active:
                battle.start(enemy)

            box = pygame.Rect(35, 500, WIDTH-70, 650)
            draw_panel(screen, box)

            title = f"SAVAŞ: {battle.enemy['name']}"
            screen.blit(font_mid.render(title, True, WHITE), (box.x+20, box.y+20))

            y = box.y + 70
            for line in battle.log[-8:]:
                screen.blit(font_small.render(line, True, WHITE), (box.x+20, y))
                y += 30

            atk = Button((80, 1020, WIDTH-160, 90), "Saldır", font_mid)
            run = Button((80, 1130, WIDTH-160, 90), "Kaç", font_mid)

            for b in [atk, run]:
                b.draw(screen, b.rect.collidepoint(pygame.mouse.get_pos()))

            pygame.display.flip()

            for e in pygame.event.get():
                if e.type == pygame.QUIT:
                    running = False

                if e.type == pygame.MOUSEBUTTONDOWN:
                    pos = pygame.mouse.get_pos()

                    if atk.clicked(pos):
                        res = battle.player_attack(state)
                        if res == "win":
                            change(scene["win"])
                        elif res == "lose":
                            change(scene["lose"])

                    if run.clicked(pos):
                        battle.run_away()
                        change("map")

            continue

        # ================= STORY =================
        if not scene:
            change("menu")
            continue

        speaker = scene.get("speaker","")
        text = scene.get("text","")

        if not done:
            typing += settings["text_speed"]
            if typing >= len(text):
                typing = len(text)
                done = True

        shown = text[:typing]

        box = pygame.Rect(35, 720, WIDTH-70, 520)
        draw_panel(screen, box)

        if speaker:
            nb = pygame.Rect(box.x, box.y-60, 320, 55)
            draw_panel(screen, nb, alpha=240)
            screen.blit(font_mid.render(speaker, True, WHITE), (nb.x+20, nb.y+10))

        y = box.y + 25
        for line in textwrap.wrap(shown, 46):
            screen.blit(font_small.render(line, True, WHITE), (box.x+25, y))
            y += 35

        choices = []

        if done:
            y = 930
            for c in scene.get("choices", []):
                if not check_condition(c.get("condition"), state):
                    continue

                b = Button((70, y, WIDTH-140, 90), c["text"], font_mid)
                b.draw(screen, b.rect.collidepoint(pygame.mouse.get_pos()))
                choices.append((b, c))
                y += 100

        pygame.display.flip()

        for e in pygame.event.get():
            if e.type == pygame.QUIT:
                running = False

            if e.type == pygame.MOUSEBUTTONDOWN:
                pos = pygame.mouse.get_pos()

                if btn_menu.clicked(pos):
                    state["scene"] = "menu"
                    menu_mode = "main"

                if btn_inv.clicked(pos):
                    change("__inventory__")

                if btn_q.clicked(pos):
                    change("__quests__")

                if btn_log.clicked(pos):
                    change("__log__")

                if not done:
                    typing = len(text)
                    done = True
                    continue

                for b, c in choices:
                    if b.clicked(pos):
                        apply_effects(c.get("effects"), state)
                        change(c["to"])