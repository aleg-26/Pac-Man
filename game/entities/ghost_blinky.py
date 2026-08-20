from game.entities.ghost import Ghost


class Blinky(Ghost):
    name = "blinky"
    color = (255, 0, 0)

    def get_chase_target(self, pacman, blinky=None):
        return (pacman.col, pacman.row)
