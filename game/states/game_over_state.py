import threading

import pygame

from game.states.base_state import BaseState
from game.core import leaderboard


class GameOverState(BaseState):
    def __init__(self, manager):
        super().__init__(manager)
        self.title_font = pygame.font.Font(None, 64)
        self.info_font = pygame.font.Font(None, 32)
        self.status_font = pygame.font.Font(None, 24)
        self.final_score = 0
        self.submit_status = "idle"

    def enter(self, score=0, player_name="Jugador", theme_key="classic", level=1, **kwargs):
        self.final_score = score
        self.submit_status = "saving"

        def _submit():
            ok = leaderboard.submit_score(player_name, score, theme_key, level)
            self.submit_status = "saved" if ok else "failed"

        threading.Thread(target=_submit, daemon=True).start()

    def handle_event(self, event):
        if event.type != pygame.KEYDOWN:
            return
        if event.key == pygame.K_r:
            self.manager.switch("ranking")
        else:
            self.manager.switch("main_menu")

    def draw(self, screen):
        screen.fill((0, 0, 0))
        title = self.title_font.render("GAME OVER", True, (255, 40, 40))
        title_rect = title.get_rect(center=(screen.get_width() // 2, screen.get_height() // 2 - 40))
        screen.blit(title, title_rect)

        score_surf = self.info_font.render(f"Puntaje final: {self.final_score}", True, (255, 255, 255))
        score_rect = score_surf.get_rect(center=(screen.get_width() // 2, screen.get_height() // 2 + 20))
        screen.blit(score_surf, score_rect)

        status_text = {
            "saving": "Guardando puntaje en el ranking global...",
            "saved": "Puntaje guardado en el ranking global",
            "failed": "No se pudo guardar (sin conexion a internet)",
        }[self.submit_status]
        status_color = {"saving": (200, 200, 100), "saved": (100, 220, 100), "failed": (220, 100, 100)}[
            self.submit_status
        ]
        status_surf = self.status_font.render(status_text, True, status_color)
        status_rect = status_surf.get_rect(center=(screen.get_width() // 2, screen.get_height() // 2 + 55))
        screen.blit(status_surf, status_rect)

        hint = self.info_font.render("R: ver ranking - Otra tecla: volver al menu", True, (150, 150, 150))
        hint_rect = hint.get_rect(center=(screen.get_width() // 2, screen.get_height() // 2 + 100))
        screen.blit(hint, hint_rect)
