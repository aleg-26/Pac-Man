class Fruit:
    def __init__(self, spawn_tile, score, lifetime=10.0):
        self.col, self.row = spawn_tile
        self.score = score
        self.lifetime = lifetime
        self.active = True

    def update(self, dt):
        if not self.active:
            return
        self.lifetime -= dt
        if self.lifetime <= 0:
            self.active = False
