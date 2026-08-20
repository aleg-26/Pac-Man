import random
from enum import Enum, auto

from game.entities.entity import Entity, UP, DOWN, LEFT, RIGHT, STOPPED, OPPOSITE
from game.ai.pathfinding import choose_direction

ALL_DIRECTIONS = (UP, DOWN, LEFT, RIGHT)


class GhostMode(Enum):
    SCATTER = auto()
    CHASE = auto()
    FRIGHTENED = auto()
    EATEN = auto()


class Ghost(Entity):
    name = "ghost"
    color = (255, 255, 255)

    def __init__(self, maze, spawn_tile, speed, scatter_target, house_target):
        super().__init__(maze, spawn_tile, speed)
        self.mode = GhostMode.SCATTER
        self.scatter_target = scatter_target
        self.house_target = house_target
        self.base_speed = speed
        self.direction = UP

    def get_chase_target(self, pacman, blinky=None):
        raise NotImplementedError

    def set_mode(self, mode):
        if mode in (GhostMode.SCATTER, GhostMode.CHASE) and self.mode in (GhostMode.SCATTER, GhostMode.CHASE):
            self.direction = OPPOSITE[self.direction]
        self.mode = mode
        if mode == GhostMode.FRIGHTENED:
            self.speed = self.base_speed * 0.5
        elif mode == GhostMode.EATEN:
            self.speed = self.base_speed * 2.0
        else:
            self.speed = self.base_speed

    def _valid_directions(self):
        options = []
        reverse = OPPOSITE[self.direction]
        for direction in ALL_DIRECTIONS:
            if direction == reverse:
                continue
            if self.can_move(direction, allow_house=True):
                options.append(direction)
        if not options and self.can_move(reverse, allow_house=True):
            options.append(reverse)
        return options

    def _decide_next_direction(self, pacman, blinky=None):
        valid = self._valid_directions()
        if not valid:
            return

        if self.mode == GhostMode.FRIGHTENED:
            self.next_direction = random.choice(valid)
            return

        if self.mode == GhostMode.SCATTER:
            target = self.scatter_target
        elif self.mode == GhostMode.EATEN:
            target = self.house_target
        else:
            target = self.get_chase_target(pacman, blinky)

        self.next_direction = choose_direction(self.col, self.row, valid, target[0], target[1])

    def update(self, dt, pacman, blinky=None):
        self._decide_next_direction(pacman, blinky)
        self.update_movement(dt, allow_house=True)

        if self.mode == GhostMode.EATEN and (self.col, self.row) == self.house_target:
            self.set_mode(GhostMode.SCATTER)
