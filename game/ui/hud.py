import pygame


class Hud:
    def __init__(self):
        self.font = pygame.font.Font(None, 28)

    def draw(self, screen, score, lives, level, text_color=(255, 255, 255)):
        score_surf = self.font.render(f"Puntaje: {score}", True, text_color)
        screen.blit(score_surf, (10, 8))

        level_surf = self.font.render(f"Nivel: {level}", True, text_color)
        level_rect = level_surf.get_rect(midtop=(screen.get_width() // 2, 8))
        screen.blit(level_surf, level_rect)

        lives_surf = self.font.render(f"Vidas: {lives}", True, text_color)
        lives_rect = lives_surf.get_rect(topright=(screen.get_width() - 10, 8))
        screen.blit(lives_surf, lives_rect)
