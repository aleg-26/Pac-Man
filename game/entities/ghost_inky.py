from game.entities.ghost import Ghost


class Inky(Ghost):
    name = "inky"
    color = (0, 255, 255)

    def get_chase_target(self, pacman, blinky=None):
        dx, dy = pacman.direction
        pivot_col = pacman.col + dx * 2
        pivot_row = pacman.row + dy * 2

        if blinky is None:
            return (pivot_col, pivot_row)

        vector_col = pivot_col - blinky.col
        vector_row = pivot_row - blinky.row
        return (blinky.col + vector_col * 2, blinky.row + vector_row * 2)
