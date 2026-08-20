import pygame

from game.settings import SCREEN_WIDTH, SCREEN_HEIGHT, FPS, WINDOW_TITLE
from game.resources import resource_path
from game.state_manager import StateManager
from game.states.main_menu_state import MainMenuState
from game.states.name_entry_state import NameEntryState
from game.states.theme_select_state import ThemeSelectState
from game.states.gameplay_state import GameplayState
from game.states.game_over_state import GameOverState
from game.states.victory_state import VictoryState
from game.states.ranking_state import RankingState


def main():
    pygame.init()
    try:
        pygame.mixer.init()
    except pygame.error:
        pass

    try:
        icon = pygame.image.load(resource_path("assets/icon.png"))
        pygame.display.set_icon(icon)
    except (pygame.error, FileNotFoundError):
        pass

    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    pygame.display.set_caption(WINDOW_TITLE)
    clock = pygame.time.Clock()

    manager = StateManager(screen)
    manager.register("main_menu", MainMenuState(manager))
    manager.register("name_entry", NameEntryState(manager))
    manager.register("theme_select", ThemeSelectState(manager))
    manager.register("gameplay", GameplayState(manager))
    manager.register("game_over", GameOverState(manager))
    manager.register("victory", VictoryState(manager))
    manager.register("ranking", RankingState(manager))

    manager.switch("main_menu")

    running = True
    while running:
        dt = clock.tick(FPS) / 1000.0
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            else:
                manager.handle_event(event)
        manager.update(dt)
        manager.draw(screen)
        pygame.display.flip()

    pygame.quit()


if __name__ == "__main__":
    main()
