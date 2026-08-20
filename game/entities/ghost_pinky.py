from game.entities.ghost import Ghost


class Pinky(Ghost):
    name = "pinky"
    color = (255, 184, 255)

    def get_chase_target(self, pacman, blinky=None):
        dx, dy = pacman.direction
        return (pacman.col + dx * 4, pacman.row + dy * 4)
