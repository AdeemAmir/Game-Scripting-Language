class Player:
    def __init__(self, health=100, speed=5):
        self.health = health
        self.speed = speed
        self.x = 100
        self.y = 100

    def __repr__(self):
        return f"Player(health={self.health}, speed={self.speed})"


class Enemy:
    def __init__(self, health=30, speed=2):
        self.health = health
        self.speed = speed
        self.x = 300
        self.y = 200

    def __repr__(self):
        return f"Enemy(health={self.health}, speed={self.speed})"


class Level:
    def __init__(self, background=0):
        self.background = background

    def __repr__(self):
        return f"Level(background={self.background})"


class GameState:
    def __init__(self):
        self.player = None
        self.enemies = []
        self.level = {}

    # New method
    def merge(self, other):
        """Merge another GameState into this one"""

        if other.player:
            self.player = other.player

        if other.enemies:
            self.enemies = other.enemies

        if other.level:
            self.level = other.level

# class GameState:
#     def __init__(self):
#         self.player = None
#         self.enemies = []
#         self.level = None

#     def __repr__(self):
#         return f"""
# GAME STATE:
#   Player: {self.player}
#   Enemies: {self.enemies}
#   Level: {self.level}
# """
