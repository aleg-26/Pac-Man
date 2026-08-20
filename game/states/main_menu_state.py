import pygame

from game.states.base_state import BaseState


class MainMenuState(BaseState):
    def __init__(self, manager):
        super().__init__(manager)
        self.title_font = pygame.font.Font(None, 72)
        self.option_font = pygame.font.Font(None, 40)
        self.options = ["Jugar", "Ranking", "Salir"]
        self.selected = 0

    def enter(self, **kwargs):
        self.selected = 0

    def handle_event(self, event):
        if event.type != pygame.KEYDOWN:
            return
        if event.key in (pygame.K_UP, pygame.K_w):
            self.selected = (self.selected - 1) % len(self.options)
        elif event.key in (pygame.K_DOWN, pygame.K_s):
            self.selected = (self.selected + 1) % len(self.options)
        elif event.key in (pygame.K_RETURN, pygame.K_SPACE):
            self._activate()
        elif event.key == pygame.K_ESCAPE:
            pygame.event.post(pygame.event.Event(pygame.QUIT))

    def _activate(self):
        choice = self.options[self.selected]
        if choice == "Jugar":
            self.manager.switch("name_entry")
        elif choice == "Ranking":
            self.manager.switch("ranking")
        elif choice == "Salir":
            pygame.event.post(pygame.event.Event(pygame.QUIT))

    def update(self, dt):
        pass

    def draw(self, screen):
        screen.fill((0, 0, 0))
        title_surf = self.title_font.render("PAC-MAN", True, (255, 220, 0))
        title_rect = title_surf.get_rect(center=(screen.get_width() // 2, screen.get_height() // 3))
        screen.blit(title_surf, title_rect)

        for i, option in enumerate(self.options):
            color = (255, 255, 255) if i == self.selected else (120, 120, 120)
            surf = self.option_font.render(option, True, color)
            rect = surf.get_rect(center=(screen.get_width() // 2, screen.get_height() // 2 + i * 50))
            screen.blit(surf, rect)
