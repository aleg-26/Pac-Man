from game.themes.theme import Theme, ThemePalette
from game.maze.layouts.christmas_layout import LAYOUT

PALETTE = ThemePalette(
    background=(5, 20, 15),
    wall_color=(30, 130, 60),
    door_color=(220, 20, 40),
    house_color=(230, 230, 240),
    pellet_color=(255, 255, 255),
    power_pellet_color=(220, 20, 40),
    pacman_color=(255, 210, 0),
    frightened_color=(80, 160, 220),
    fruit_color=(220, 20, 40),
    hud_text_color=(255, 255, 255),
)

THEME = Theme(
    key="christmas",
    display_name="Navidad",
    layout=LAYOUT,
    palette=PALETTE,
)
