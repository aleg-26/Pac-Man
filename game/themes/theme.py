from dataclasses import dataclass, field


@dataclass
class ThemePalette:
    background: tuple
    wall_color: tuple
    door_color: tuple
    house_color: tuple
    pellet_color: tuple
    power_pellet_color: tuple
    pacman_color: tuple
    frightened_color: tuple
    fruit_color: tuple
    hud_text_color: tuple


@dataclass
class Theme:
    key: str
    display_name: str
    layout: list
    palette: ThemePalette
    ghost_colors: dict = field(default_factory=dict)
    music_track: str = None
    sfx_overrides: dict = field(default_factory=dict)

    def ghost_color(self, ghost_name, default_color):
        return self.ghost_colors.get(ghost_name, default_color)
