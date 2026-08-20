import threading

import pygame

from game.states.base_state import BaseState
from game.core import leaderboard

MEDAL_COLORS = [(255, 215, 0), (200, 200, 200), (205, 127, 50)]
THEME_DISPLAY_NAMES = {
    "classic": "Clasico",
    "beach": "Playa",
    "halloween": "Halloween",
    "christmas": "Navidad",
}


class RankingState(BaseState):
    def __init__(self, manager):
        super().__init__(manager)
        self.title_font = pygame.font.Font(None, 48)
        self.row_font = pygame.font.Font(None, 28)
        self.hint_font = pygame.font.Font(None, 24)
        self.scores = []
        self.status = "loading"

    def enter(self, **kwargs):
        self.scores = []
        self.status = "loading"

        def _fetch():
            result = leaderboard.fetch_top_scores(10)
            if result is None:
                self.status = "offline"
            else:
                self.scores = result
                self.status = "empty" if not result else "loaded"

        threading.Thread(target=_fetch, daemon=True).start()

    def handle_event(self, event):
        if event.type == pygame.KEYDOWN:
            self.manager.switch("main_menu")

    def draw(self, screen):
        screen.fill((0, 0, 0))
        title = self.title_font.render("Ranking Global", True, (255, 220, 0))
        title_rect = title.get_rect(center=(screen.get_width() // 2, 60))
        screen.blit(title, title_rect)

        if self.status == "loading":
            self._draw_message(screen, "Cargando ranking...", (200, 200, 200))
        elif self.status == "offline":
            self._draw_message(screen, "Sin conexion a internet", (220, 100, 100))
        elif self.status == "empty":
            self._draw_message(screen, "Aun no hay puntajes guardados", (200, 200, 200))
        else:
            start_y = 130
            for i, entry in enumerate(self.scores):
                color = MEDAL_COLORS[i] if i < 3 else (255, 255, 255)
                theme_name = THEME_DISPLAY_NAMES.get(entry.get("theme", "classic"), entry.get("theme", ""))
                line = f"{i + 1:>2}. {entry['name']:<12} {entry['score']:>6}  {theme_name}"
                surf = self.row_font.render(line, True, color)
                rect = surf.get_rect(midtop=(screen.get_width() // 2, start_y + i * 34))
                screen.blit(surf, rect)

        hint = self.hint_font.render("Presiona cualquier tecla para volver al menu", True, (150, 150, 150))
        hint_rect = hint.get_rect(center=(screen.get_width() // 2, screen.get_height() - 30))
        screen.blit(hint, hint_rect)

    def _draw_message(self, screen, text, color):
        surf = self.row_font.render(text, True, color)
        rect = surf.get_rect(center=(screen.get_width() // 2, screen.get_height() // 2))
        screen.blit(surf, rect)
