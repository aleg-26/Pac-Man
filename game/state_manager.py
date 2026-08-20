class StateManager:
    def __init__(self, screen):
        self.screen = screen
        self.states = {}
        self.stack = []
        self.player_name = ""

    def register(self, key, state):
        self.states[key] = state

    def switch(self, key, **kwargs):
        self.stack.clear()
        self.stack.append(self.states[key])
        self.stack[-1].enter(**kwargs)

    def push(self, key, **kwargs):
        self.stack.append(self.states[key])
        self.stack[-1].enter(**kwargs)

    def pop(self):
        if len(self.stack) > 1:
            self.stack.pop()

    @property
    def current(self):
        return self.stack[-1] if self.stack else None

    def handle_event(self, event):
        if self.current:
            self.current.handle_event(event)

    def update(self, dt):
        if self.current:
            self.current.update(dt)

    def draw(self, screen):
        if self.current:
            self.current.draw(screen)
