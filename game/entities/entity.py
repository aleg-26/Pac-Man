UP = (0, -1)
DOWN = (0, 1)
LEFT = (-1, 0)
RIGHT = (1, 0)
STOPPED = (0, 0)

OPPOSITE = {
    UP: DOWN,
    DOWN: UP,
    LEFT: RIGHT,
    RIGHT: LEFT,
    STOPPED: STOPPED,
}


class Entity:
    """Moves tile-to-tile using a 0..1 progress fraction instead of raw floats,
    so wall/turn decisions are only ever made exactly at tile boundaries."""

    def __init__(self, maze, spawn_tile, speed_tiles_per_sec):
        self.maze = maze
        self.tile_col, self.tile_row = spawn_tile
        self.progress = 0.0
        self.direction = STOPPED
        self.next_direction = STOPPED
        self.speed = speed_tiles_per_sec

    @property
    def col(self):
        return self.tile_col

    @property
    def row(self):
        return self.tile_row

    def pixel_pos(self, tile_size, y_offset=0):
        dx, dy = self.direction
        x = (self.tile_col + dx * self.progress) * tile_size + tile_size / 2
        y = (self.tile_row + dy * self.progress) * tile_size + tile_size / 2 + y_offset
        return (x, y)

    def can_move(self, direction, allow_house=True):
        if direction == STOPPED:
            return False
        dx, dy = direction
        col = self.tile_col + dx
        row = self.tile_row + dy
        return self.maze.is_walkable(col, row, allow_house=allow_house)

    def _arrive_at_next_tile(self, allow_house):
        dx, dy = self.direction
        self.tile_col += dx
        self.tile_row += dy

        wrapped = self.maze.wrap(self.tile_col, self.tile_row)
        if wrapped != (self.tile_col, self.tile_row):
            self.tile_col, self.tile_row = wrapped

        if self.next_direction != STOPPED and self.can_move(self.next_direction, allow_house):
            self.direction = self.next_direction
        elif not self.can_move(self.direction, allow_house):
            self.direction = STOPPED

    def update_movement(self, dt, allow_house=True):
        if self.direction == STOPPED:
            if self.next_direction != STOPPED and self.can_move(self.next_direction, allow_house):
                self.direction = self.next_direction
            else:
                return

        self.progress += self.speed * dt
        while self.progress >= 1.0:
            overflow = self.progress - 1.0
            self._arrive_at_next_tile(allow_house)
            if self.direction == STOPPED:
                self.progress = 0.0
                break
            self.progress = overflow
