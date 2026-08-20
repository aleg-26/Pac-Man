from game.themes.theme_config.classic import THEME as CLASSIC_THEME
from game.themes.theme_config.beach import THEME as BEACH_THEME
from game.themes.theme_config.halloween import THEME as HALLOWEEN_THEME
from game.themes.theme_config.christmas import THEME as CHRISTMAS_THEME

THEMES = {
    "classic": CLASSIC_THEME,
    "beach": BEACH_THEME,
    "halloween": HALLOWEEN_THEME,
    "christmas": CHRISTMAS_THEME,
}


def get_theme(key):
    return THEMES.get(key, CLASSIC_THEME)


def all_themes():
    return list(THEMES.values())


def register_theme(theme):
    THEMES[theme.key] = theme
