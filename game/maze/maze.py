from game.maze.tile_types import TileType, CHAR_TO_BASE_TILE, WALKABLE_TILES

GHOST_SPAWN_CHARS = {"1", "2", "3", "4"}


class Maze:
    def __init__(self, layout):
        self.layout = layout
        self.height = len(layout)
        self.width = len(layout[0])

        self.tiles = [[TileType.WALL for _ in range(self.width)] for _ in range(self.height)]
        self.pellets = set()
        self.power_pellets = set()
        self.tunnels = {}
        self.pacman_spawn = None
        self.ghost_spawns = {}
        self.ghost_house_door = None

        self._parse()

    def _parse(self):
        tunnel_rows = {}
        for row, line in enumerate(self.layout):
            for col, ch in enumerate(line):
                tile = CHAR_TO_BASE_TILE[ch]
                self.tiles[row][col] = tile

                if ch == ".":
                    self.pellets.add((col, row))
                elif ch == "o":
                    self.power_pellets.add((col, row))
                elif ch == "P":
                    self.pacman_spawn = (col, row)
                elif ch in GHOST_SPAWN_CHARS:
                    self.ghost_spawns[int(ch)] = (col, row)
                elif ch == "T":
                    tunnel_rows.setdefault(row, []).append(col)
                elif ch == "-":
                    self.ghost_house_door = (col, row)

        for row, cols in tunnel_rows.items():
            if len(cols) == 2:
                left, right = sorted(cols)
                self.tunnels[(left, row)] = (right, row)
                self.tunnels[(right, row)] = (left, row)

    def tile_at(self, col, row):
        if 0 <= row < self.height and 0 <= col < self.width:
            return self.tiles[row][col]
        return TileType.VOID

    def is_wall(self, col, row):
        return self.tile_at(col, row) == TileType.WALL

    def is_walkable(self, col, row, allow_house=True):
        tile = self.tile_at(col, row)
        if tile == TileType.GHOST_HOUSE and not allow_house:
            return False
        return tile in WALKABLE_TILES

    def wrap(self, col, row):
        if (col, row) in self.tunnels:
            return self.tunnels[(col, row)]
        return (col, row)

    def eat_pellet(self, col, row):
        if (col, row) in self.pellets:
            self.pellets.discard((col, row))
            return "pellet"
        if (col, row) in self.power_pellets:
            self.power_pellets.discard((col, row))
            return "power_pellet"
        return None

    def remaining_pellets(self):
        return len(self.pellets) + len(self.power_pellets)

    def reset_pellets(self):
        self.pellets.clear()
        self.power_pellets.clear()
        for row, line in enumerate(self.layout):
            for col, ch in enumerate(line):
                if ch == ".":
                    self.pellets.add((col, row))
                elif ch == "o":
                    self.power_pellets.add((col, row))
