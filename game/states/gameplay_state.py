import pygame

from game.states.base_state import BaseState
from game.maze.maze import Maze
from game.themes.theme_registry import get_theme
from game.entities.pacman import PacMan
from game.entities.ghost import GhostMode
from game.entities.ghost_blinky import Blinky
from game.entities.ghost_pinky import Pinky
from game.entities.ghost_inky import Inky
from game.entities.ghost_clyde import Clyde
from game.entities.fruit import Fruit
from game.ui.hud import Hud
from game.audio.sound_manager import SoundManager
from game.core import scoring, level_manager
from game.settings import (
    TILE_SIZE,
    HUD_HEIGHT,
    STARTING_LIVES,
    MAX_LEVEL,
    SCATTER_DURATION,
    CHASE_DURATION,
)

class GameplayState(BaseState):
    def __init__(self, manager):
        super().__init__(manager)
        self.hud = Hud()
        self.sound_manager = SoundManager()
        self.theme = None
        self.maze = None
        self.pacman = None
        self.ghosts = []
        self.blinky = None
        self.score = 0
        self.lives = STARTING_LIVES
        self.level = 1
        self.mode_timer = 0.0
        self.scattering = True
        self.frightened_timer = 0.0
        self.ghost_eat_chain = 0
        self.fruit = None
        self.fruit_spawned_this_level = False
        self.initial_pellet_count = 1
        self.paused = False
        self.level_message_timer = 0.0
        self.overlay_font = None

    def enter(self, theme_key="classic", **kwargs):
        self.theme = get_theme(theme_key)
        self.sound_manager.set_theme(self.theme)
        self.maze = Maze(self.theme.layout)
        self.score = 0
        self.lives = STARTING_LIVES
        self.level = 1
        self._start_level()

    def _start_level(self):
        self.maze.reset_pellets()
        self.initial_pellet_count = max(self.maze.remaining_pellets(), 1)
        self.mode_timer = 0.0
        self.scattering = True
        self.frightened_timer = 0.0
        self.ghost_eat_chain = 0
        self.fruit = None
        self.fruit_spawned_this_level = False
        self.paused = False
        self.level_message_timer = 1.5
        if self.overlay_font is None:
            self.overlay_font = pygame.font.Font(None, 48)
        self._spawn_pacman()
        self._spawn_ghosts()

    def _spawn_pacman(self):
        speed = level_manager.pacman_speed_for_level(self.level)
        self.pacman = PacMan(self.maze, self.maze.pacman_spawn, speed)

    def _spawn_ghosts(self):
        house_target = self.maze.ghost_house_door or self.maze.ghost_spawns[1]
        w, h = self.maze.width, self.maze.height
        corners = {
            "top_left": (1, 1),
            "top_right": (w - 2, 1),
            "bottom_left": (1, h - 2),
            "bottom_right": (w - 2, h - 2),
        }
        speed = level_manager.ghost_speed_for_level(self.level)

        self.blinky = Blinky(self.maze, self.maze.ghost_spawns[1], speed, corners["top_right"], house_target)
        pinky = Pinky(self.maze, self.maze.ghost_spawns[2], speed, corners["top_left"], house_target)
        inky = Inky(self.maze, self.maze.ghost_spawns[3], speed, corners["bottom_right"], house_target)
        clyde = Clyde(self.maze, self.maze.ghost_spawns[4], speed, corners["bottom_left"], house_target)

        self.ghosts = [self.blinky, pinky, inky, clyde]

    def handle_event(self, event):
        if event.type != pygame.KEYDOWN:
            return
        if event.key == pygame.K_ESCAPE:
            self.manager.switch("main_menu")
        elif event.key == pygame.K_p:
            self.paused = not self.paused

    def update(self, dt):
        if self.paused:
            return

        if self.level_message_timer > 0:
            self.level_message_timer -= dt
            return

        keys = pygame.key.get_pressed()
        self.pacman.handle_input(keys)
        self.pacman.update(dt)

        self._update_mode_timer(dt)

        for ghost in self.ghosts:
            ghost.update(dt, self.pacman, self.blinky)

        self._handle_pellets()
        self._handle_fruit(dt)
        self._handle_ghost_collisions()

        if self.maze.remaining_pellets() == 0:
            self._advance_level()

    def _update_mode_timer(self, dt):
        if self.frightened_timer > 0:
            self.frightened_timer -= dt
            if self.frightened_timer <= 0:
                for ghost in self.ghosts:
                    if ghost.mode == GhostMode.FRIGHTENED:
                        ghost.set_mode(GhostMode.SCATTER if self.scattering else GhostMode.CHASE)
            return

        self.mode_timer += dt
        duration = SCATTER_DURATION if self.scattering else CHASE_DURATION
        if self.mode_timer >= duration:
            self.mode_timer = 0.0
            self.scattering = not self.scattering
            new_mode = GhostMode.SCATTER if self.scattering else GhostMode.CHASE
            for ghost in self.ghosts:
                if ghost.mode in (GhostMode.SCATTER, GhostMode.CHASE):
                    ghost.set_mode(new_mode)

    def _handle_pellets(self):
        result = self.maze.eat_pellet(self.pacman.col, self.pacman.row)
        if result == "pellet":
            self._add_score(scoring.PELLET_SCORE)
            self.sound_manager.play("pellet")
        elif result == "power_pellet":
            self._add_score(scoring.POWER_PELLET_SCORE)
            self.sound_manager.play("power_pellet")
            self.frightened_timer = level_manager.frightened_duration_for_level(self.level)
            self.ghost_eat_chain = 0
            for ghost in self.ghosts:
                if ghost.mode not in (GhostMode.EATEN,):
                    ghost.set_mode(GhostMode.FRIGHTENED)

        eaten_ratio = 1 - (self.maze.remaining_pellets() / self.initial_pellet_count)
        if not self.fruit_spawned_this_level and eaten_ratio >= 0.5:
            self.fruit_spawned_this_level = True
            fruit_tile = self.maze.ghost_house_door or self.maze.pacman_spawn
            self.fruit = Fruit(fruit_tile, level_manager.fruit_score_for_level(self.level))

    def _handle_fruit(self, dt):
        if self.fruit is None:
            return
        self.fruit.update(dt)
        if not self.fruit.active:
            self.fruit = None
            return
        if (self.pacman.col, self.pacman.row) == (self.fruit.col, self.fruit.row):
            self._add_score(self.fruit.score)
            self.fruit = None

    def _add_score(self, amount):
        had_extra_life = self.score // scoring.EXTRA_LIFE_SCORE
        self.score += amount
        has_extra_life = self.score // scoring.EXTRA_LIFE_SCORE
        if has_extra_life > had_extra_life:
            self.lives += 1
            self.sound_manager.play("extra_life")

    def _handle_ghost_collisions(self):
        for ghost in self.ghosts:
            if (ghost.col, ghost.row) != (self.pacman.col, self.pacman.row):
                continue
            if ghost.mode == GhostMode.FRIGHTENED:
                self._add_score(scoring.GHOST_SCORES[min(self.ghost_eat_chain, len(scoring.GHOST_SCORES) - 1)])
                self.ghost_eat_chain += 1
                ghost.set_mode(GhostMode.EATEN)
                self.sound_manager.play("ghost_eaten")
            elif ghost.mode == GhostMode.EATEN:
                continue
            else:
                self._pacman_die()
                return

    def _pacman_die(self):
        self.sound_manager.play("death")
        self.lives -= 1
        if self.lives <= 0:
            self.manager.switch("game_over", **self._score_submission_kwargs())
            return
        self.pacman.reset(self.maze.pacman_spawn)
        self._spawn_ghosts()

    def _advance_level(self):
        self.level += 1
        if self.level > MAX_LEVEL:
            self.manager.switch("victory", **self._score_submission_kwargs())
            return
        self._start_level()

    def _score_submission_kwargs(self):
        player_name = getattr(self.manager, "player_name", "") or "Jugador"
        return {
            "score": self.score,
            "player_name": player_name,
            "theme_key": self.theme.key,
            "level": self.level,
        }

    def draw(self, screen):
        palette = self.theme.palette
        screen.fill(palette.background)
        self._draw_maze(screen)
        self._draw_fruit(screen)
        self._draw_ghosts(screen)
        self._draw_pacman(screen)
        self.hud.draw(screen, self.score, self.lives, self.level, palette.hud_text_color)

        if self.level_message_timer > 0:
            self._draw_overlay_text(screen, f"NIVEL {self.level}")
        elif self.paused:
            self._draw_overlay_text(screen, "PAUSA")

    def _draw_overlay_text(self, screen, text):
        surf = self.overlay_font.render(text, True, (255, 255, 255))
        rect = surf.get_rect(center=(screen.get_width() // 2, screen.get_height() // 2))
        backdrop = pygame.Surface((rect.width + 40, rect.height + 20))
        backdrop.set_alpha(180)
        backdrop.fill((0, 0, 0))
        backdrop_rect = backdrop.get_rect(center=rect.center)
        screen.blit(backdrop, backdrop_rect)
        screen.blit(surf, rect)

    def _draw_fruit(self, screen):
        if self.fruit is None:
            return
        x = self.fruit.col * TILE_SIZE + TILE_SIZE // 2
        y = self.fruit.row * TILE_SIZE + TILE_SIZE // 2 + HUD_HEIGHT
        pygame.draw.circle(screen, self.theme.palette.fruit_color, (x, y), int(TILE_SIZE * 0.4))

    def _draw_maze(self, screen):
        from game.maze.tile_types import TileType

        palette = self.theme.palette

        for row in range(self.maze.height):
            for col in range(self.maze.width):
                tile = self.maze.tile_at(col, row)
                x, y = col * TILE_SIZE, row * TILE_SIZE + HUD_HEIGHT
                if tile == TileType.WALL:
                    pygame.draw.rect(screen, palette.wall_color, (x, y, TILE_SIZE, TILE_SIZE))
                elif tile == TileType.DOOR:
                    pygame.draw.rect(screen, palette.door_color, (x, y, TILE_SIZE, TILE_SIZE))
                elif tile == TileType.GHOST_HOUSE:
                    pygame.draw.rect(screen, palette.house_color, (x, y, TILE_SIZE, TILE_SIZE))

        for (col, row) in self.maze.pellets:
            cx, cy = col * TILE_SIZE + TILE_SIZE // 2, row * TILE_SIZE + TILE_SIZE // 2 + HUD_HEIGHT
            pygame.draw.circle(screen, palette.pellet_color, (cx, cy), 2)

        for (col, row) in self.maze.power_pellets:
            cx, cy = col * TILE_SIZE + TILE_SIZE // 2, row * TILE_SIZE + TILE_SIZE // 2 + HUD_HEIGHT
            pygame.draw.circle(screen, palette.power_pellet_color, (cx, cy), 6)

    def _draw_pacman(self, screen):
        import math

        x, y = self.pacman.pixel_pos(TILE_SIZE, HUD_HEIGHT)
        radius = int(TILE_SIZE * 0.45)
        color = self.theme.palette.pacman_color

        pygame.draw.circle(screen, color, (int(x), int(y)), radius)

        if not self.pacman.mouth_open:
            return

        facing_angles = {(1, 0): 0, (0, 1): 90, (-1, 0): 180, (0, -1): 270}
        base_angle = facing_angles.get(self.pacman.facing, 0)
        mouth_half_width = 28
        mouth_points = [(x, y)]
        for a in range(-mouth_half_width, mouth_half_width + 1, 10):
            angle = math.radians(base_angle + a)
            mouth_points.append((x + radius * math.cos(angle), y + radius * math.sin(angle)))
        pygame.draw.polygon(screen, self.theme.palette.background, mouth_points)

    def _draw_ghosts(self, screen):
        radius = int(TILE_SIZE * 0.45)
        palette = self.theme.palette
        for ghost in self.ghosts:
            x, y = ghost.pixel_pos(TILE_SIZE, HUD_HEIGHT)
            default_color = self.theme.ghost_color(ghost.name, ghost.color)
            if ghost.mode == GhostMode.FRIGHTENED:
                ending_soon = self.frightened_timer <= 2.0
                blinking = ending_soon and int(self.frightened_timer * 5) % 2 == 0
                color = (255, 255, 255) if blinking else palette.frightened_color
            else:
                color = default_color
            pygame.draw.circle(screen, color, (int(x), int(y)), radius)
