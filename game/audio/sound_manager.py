import pygame

from game.resources import resource_path

SOUND_NAMES = ("pellet", "power_pellet", "ghost_eaten", "death", "extra_life", "siren")


class SoundManager:
    def __init__(self, theme=None):
        self.sounds = {}
        self.set_theme(theme)

    def set_theme(self, theme):
        self.theme = theme
        self.sounds = {name: self._load(name) for name in SOUND_NAMES}

    def _load(self, name):
        path = None
        if self.theme is not None and name in self.theme.sfx_overrides:
            override_path = resource_path(f"assets/sfx/themes/{self.theme.key}/{self.theme.sfx_overrides[name]}")
            if self._exists(override_path):
                path = override_path
        if path is None:
            path = resource_path(f"assets/sfx/common/{name}.wav")

        try:
            return pygame.mixer.Sound(path)
        except (pygame.error, FileNotFoundError):
            return None

    @staticmethod
    def _exists(path):
        import os

        return os.path.isfile(path)

    def play(self, name):
        sound = self.sounds.get(name)
        if sound is not None:
            sound.play()
