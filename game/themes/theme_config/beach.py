from game.themes.theme import Theme, ThemePalette
from game.maze.layouts.beach_layout import LAYOUT

PALETTE = ThemePalette(
    background=(10, 40, 60),
    wall_color=(240, 210, 120),
    door_color=(255, 140, 120),
    house_color=(200, 170, 100),
    pellet_color=(255, 255, 255),
    power_pellet_color=(255, 245, 200),
    pacman_color=(255, 210, 0),
    frightened_color=(60, 140, 220),
    fruit_color=(255, 140, 60),
    hud_text_color=(255, 255, 255),
)

THEME = Theme(
    key="beach",
    display_name="Playa",
    layout=LAYOUT,
    palette=PALETTE,
)
