from game.entities.ghost import Ghost

FLEE_DISTANCE_TILES = 8


class Clyde(Ghost):
    name = "clyde"
    color = (255, 184, 82)

    def get_chase_target(self, pacman, blinky=None):
        distance_sq = (self.col - pacman.col) ** 2 + (self.row - pacman.row) ** 2
        if distance_sq > FLEE_DISTANCE_TILES ** 2:
            return (pacman.col, pacman.row)
        return self.scatter_target
