from game.themes.theme import Theme, ThemePalette
from game.maze.layouts.halloween_layout import LAYOUT

PALETTE = ThemePalette(
    background=(10, 5, 15),
    wall_color=(140, 60, 200),
    door_color=(255, 130, 0),
    house_color=(30, 20, 35),
    pellet_color=(255, 140, 0),
    power_pellet_color=(255, 170, 40),
    pacman_color=(255, 150, 0),
    frightened_color=(90, 40, 140),
    fruit_color=(150, 50, 20),
    hud_text_color=(255, 150, 0),
)

THEME = Theme(
    key="halloween",
    display_name="Halloween",
    layout=LAYOUT,
    palette=PALETTE,
)
