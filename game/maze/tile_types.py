from enum import Enum, auto


class TileType(Enum):
    WALL = auto()
    EMPTY = auto()
    PELLET = auto()
    POWER_PELLET = auto()
    TUNNEL = auto()
    DOOR = auto()
    GHOST_HOUSE = auto()
    VOID = auto()


CHAR_TO_BASE_TILE = {
    "#": TileType.WALL,
    " ": TileType.VOID,
    ".": TileType.PELLET,
    "o": TileType.POWER_PELLET,
    "T": TileType.TUNNEL,
    "-": TileType.DOOR,
    "H": TileType.GHOST_HOUSE,
    "P": TileType.EMPTY,
    "1": TileType.GHOST_HOUSE,
    "2": TileType.GHOST_HOUSE,
    "3": TileType.GHOST_HOUSE,
    "4": TileType.GHOST_HOUSE,
}

WALKABLE_TILES = {
    TileType.EMPTY,
    TileType.PELLET,
    TileType.POWER_PELLET,
    TileType.TUNNEL,
    TileType.DOOR,
    TileType.GHOST_HOUSE,
}
