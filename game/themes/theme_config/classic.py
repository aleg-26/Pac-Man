from game.themes.theme import Theme, ThemePalette
from game.maze.layouts.classic_layout import LAYOUT

PALETTE = ThemePalette(
    background=(0, 0, 0),
    wall_color=(33, 33, 222),
    door_color=(255, 105, 180),
    house_color=(40, 40, 40),
    pellet_color=(255, 184, 174),
    power_pellet_color=(255, 184, 174),
    pacman_color=(255, 220, 0),
    frightened_color=(33, 33, 255),
    fruit_color=(255, 80, 80),
    hud_text_color=(255, 255, 255),
)

THEME = Theme(
    key="classic",
    display_name="Clasico",
    layout=LAYOUT,
    palette=PALETTE,
)
