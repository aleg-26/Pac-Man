import pygame

from game.entities.entity import Entity, UP, DOWN, LEFT, RIGHT, STOPPED


class PacMan(Entity):
    def __init__(self, maze, spawn_tile, speed):
        super().__init__(maze, spawn_tile, speed)
        self.mouth_timer = 0.0
        self.mouth_open = True
        self.facing = RIGHT

    def handle_input(self, keys):
        if keys[pygame.K_UP] or keys[pygame.K_w]:
            self.next_direction = UP
        elif keys[pygame.K_DOWN] or keys[pygame.K_s]:
            self.next_direction = DOWN
        elif keys[pygame.K_LEFT] or keys[pygame.K_a]:
            self.next_direction = LEFT
        elif keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            self.next_direction = RIGHT

    def update(self, dt):
        self.update_movement(dt, allow_house=False)
        if self.direction != STOPPED:
            self.facing = self.direction

        self.mouth_timer += dt
        if self.mouth_timer >= 0.1:
            self.mouth_timer = 0.0
            self.mouth_open = not self.mouth_open

    def reset(self, spawn_tile):
        self.tile_col, self.tile_row = spawn_tile
        self.progress = 0.0
        self.direction = STOPPED
        self.next_direction = STOPPED
        self.facing = RIGHT
