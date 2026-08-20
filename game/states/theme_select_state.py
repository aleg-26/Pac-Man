import pygame

from game.states.base_state import BaseState
from game.themes.theme_registry import all_themes


class ThemeSelectState(BaseState):
    def __init__(self, manager):
        super().__init__(manager)
        self.title_font = pygame.font.Font(None, 56)
        self.option_font = pygame.font.Font(None, 40)
        self.themes = []
        self.selected = 0

    def enter(self, **kwargs):
        self.themes = all_themes()
        self.selected = 0

    def handle_event(self, event):
        if event.type != pygame.KEYDOWN:
            return
        if event.key in (pygame.K_UP, pygame.K_w, pygame.K_LEFT, pygame.K_a):
            self.selected = (self.selected - 1) % len(self.themes)
        elif event.key in (pygame.K_DOWN, pygame.K_s, pygame.K_RIGHT, pygame.K_d):
            self.selected = (self.selected + 1) % len(self.themes)
        elif event.key in (pygame.K_RETURN, pygame.K_SPACE):
            theme = self.themes[self.selected]
            self.manager.switch("gameplay", theme_key=theme.key)
        elif event.key == pygame.K_ESCAPE:
            self.manager.switch("main_menu")

    def draw(self, screen):
        screen.fill((0, 0, 0))
        title = self.title_font.render("Elige un tema", True, (255, 220, 0))
        title_rect = title.get_rect(center=(screen.get_width() // 2, screen.get_height() // 4))
        screen.blit(title, title_rect)

        for i, theme in enumerate(self.themes):
            color = (255, 255, 255) if i == self.selected else (120, 120, 120)
            surf = self.option_font.render(theme.display_name, True, color)
            rect = surf.get_rect(center=(screen.get_width() // 2, screen.get_height() // 2 + i * 50))
            screen.blit(surf, rect)
