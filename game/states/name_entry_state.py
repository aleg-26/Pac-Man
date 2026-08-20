import pygame

from game.states.base_state import BaseState
from game.core import leaderboard

MAX_NAME_LEN = 12


class NameEntryState(BaseState):
    def __init__(self, manager):
        super().__init__(manager)
        self.title_font = pygame.font.Font(None, 48)
        self.input_font = pygame.font.Font(None, 44)
        self.hint_font = pygame.font.Font(None, 26)
        self.text = ""

    def enter(self, **kwargs):
        self.text = getattr(self.manager, "player_name", "") or leaderboard.load_last_username()

    def handle_event(self, event):
        if event.type != pygame.KEYDOWN:
            return
        if event.key == pygame.K_RETURN:
            name = self.text.strip() or "Jugador"
            self.manager.player_name = name
            leaderboard.save_last_username(name)
            self.manager.switch("theme_select")
        elif event.key == pygame.K_ESCAPE:
            self.manager.switch("main_menu")
        elif event.key == pygame.K_BACKSPACE:
            self.text = self.text[:-1]
        else:
            ch = event.unicode
            if ch and ch.isprintable() and len(self.text) < MAX_NAME_LEN:
                self.text += ch

    def draw(self, screen):
        screen.fill((0, 0, 0))
        title = self.title_font.render("Ingresa tu nombre", True, (255, 220, 0))
        title_rect = title.get_rect(center=(screen.get_width() // 2, screen.get_height() // 3))
        screen.blit(title, title_rect)

        box_rect = pygame.Rect(0, 0, 340, 56)
        box_rect.center = (screen.get_width() // 2, screen.get_height() // 2)
        pygame.draw.rect(screen, (255, 255, 255), box_rect, 2)

        show_cursor = (pygame.time.get_ticks() // 500) % 2 == 0
        display_text = self.text + ("_" if show_cursor else "")
        text_surf = self.input_font.render(display_text, True, (255, 255, 255))
        text_rect = text_surf.get_rect(midleft=(box_rect.x + 14, box_rect.centery))
        screen.blit(text_surf, text_rect)

        hint = self.hint_font.render("Enter para continuar - Esc para volver", True, (150, 150, 150))
        hint_rect = hint.get_rect(center=(screen.get_width() // 2, box_rect.bottom + 40))
        screen.blit(hint, hint_rect)
