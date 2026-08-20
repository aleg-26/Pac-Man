from collections import deque

import pytest

from game.maze.maze import Maze
from game.maze.tile_types import WALKABLE_TILES
from game.maze.layouts.classic_layout import LAYOUT as CLASSIC_LAYOUT
from game.maze.layouts.beach_layout import LAYOUT as BEACH_LAYOUT
from game.maze.layouts.halloween_layout import LAYOUT as HALLOWEEN_LAYOUT
from game.maze.layouts.christmas_layout import LAYOUT as CHRISTMAS_LAYOUT

ALL_LAYOUTS = {
    "classic": CLASSIC_LAYOUT,
    "beach": BEACH_LAYOUT,
    "halloween": HALLOWEEN_LAYOUT,
    "christmas": CHRISTMAS_LAYOUT,
}


def _build_maze(layout=CLASSIC_LAYOUT):
    return Maze(layout)


def test_layout_is_rectangular():
    widths = {len(row) for row in CLASSIC_LAYOUT}
    assert len(widths) == 1


@pytest.mark.parametrize("layout", ALL_LAYOUTS.values(), ids=ALL_LAYOUTS.keys())
def test_theme_layout_is_rectangular(layout):
    widths = {len(row) for row in layout}
    assert len(widths) == 1


@pytest.mark.parametrize("layout", ALL_LAYOUTS.values(), ids=ALL_LAYOUTS.keys())
def test_theme_has_pacman_spawn_and_ghost_spawns(layout):
    maze = _build_maze(layout)
    assert maze.pacman_spawn is not None
    assert set(maze.ghost_spawns.keys()) == {1, 2, 3, 4}


@pytest.mark.parametrize("layout", ALL_LAYOUTS.values(), ids=ALL_LAYOUTS.keys())
def test_theme_has_four_power_pellets(layout):
    maze = _build_maze(layout)
    assert len(maze.power_pellets) == 4


@pytest.mark.parametrize("layout", ALL_LAYOUTS.values(), ids=ALL_LAYOUTS.keys())
def test_theme_tunnels_are_paired(layout):
    maze = _build_maze(layout)
    assert len(maze.tunnels) > 0
    for a, b in maze.tunnels.items():
        assert maze.tunnels[b] == a


def test_has_pacman_spawn_and_ghost_spawns():
    maze = _build_maze()
    assert maze.pacman_spawn is not None
    assert set(maze.ghost_spawns.keys()) == {1, 2, 3, 4}


def test_has_power_pellets():
    maze = _build_maze()
    assert len(maze.power_pellets) == 4


def test_tunnels_are_paired():
    maze = _build_maze()
    for a, b in maze.tunnels.items():
        assert maze.tunnels[b] == a


@pytest.mark.parametrize("layout", ALL_LAYOUTS.values(), ids=ALL_LAYOUTS.keys())
def test_theme_maze_fully_connected(layout):
    maze = _build_maze(layout)

    start = None
    for row in range(maze.height):
        for col in range(maze.width):
            if maze.is_walkable(col, row):
                start = (col, row)
                break
        if start:
            break

    assert start is not None

    visited = {start}
    queue = deque([start])
    while queue:
        col, row = queue.popleft()
        neighbors = [(col + 1, row), (col - 1, row), (col, row + 1), (col, row - 1)]
        if (col, row) in maze.tunnels:
            neighbors.append(maze.tunnels[(col, row)])
        for ncol, nrow in neighbors:
            if (ncol, nrow) not in visited and maze.is_walkable(ncol, nrow):
                visited.add((ncol, nrow))
                queue.append((ncol, nrow))

    total_walkable = sum(
        1
        for row in range(maze.height)
        for col in range(maze.width)
        if maze.tile_at(col, row) in WALKABLE_TILES
    )
    assert len(visited) == total_walkable


def test_maze_fully_connected():
    maze = _build_maze()

    start = None
    for row in range(maze.height):
        for col in range(maze.width):
            if maze.is_walkable(col, row):
                start = (col, row)
                break
        if start:
            break

    assert start is not None

    visited = {start}
    queue = deque([start])
    while queue:
        col, row = queue.popleft()
        neighbors = [(col + 1, row), (col - 1, row), (col, row + 1), (col, row - 1)]
        if (col, row) in maze.tunnels:
            neighbors.append(maze.tunnels[(col, row)])
        for ncol, nrow in neighbors:
            if (ncol, nrow) not in visited and maze.is_walkable(ncol, nrow):
                visited.add((ncol, nrow))
                queue.append((ncol, nrow))

    total_walkable = sum(
        1
        for row in range(maze.height)
        for col in range(maze.width)
        if maze.tile_at(col, row) in WALKABLE_TILES
    )
    assert len(visited) == total_walkable
