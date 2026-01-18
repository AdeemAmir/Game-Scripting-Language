from compiler.ast_nodes import *
from engine.game_state import GameState
from engine.entities import Player, Enemy


class Interpreter:
    def __init__(self, logger=None):
        self.logger = logger
        self.state = GameState()
        self.enemy_defaults = {}
        self.level_config = {}
        self.events = {}

    def log(self, msg):
        if self.logger:
            self.logger.log("INTERPRETER", msg)

    def interpret(self, ast_list):
        self.log("Starting interpretation...")
        for ast in ast_list:
            for node in ast.blocks:
                self.visit(node)

        self.apply_level_config()
        self.log("Interpretation complete.")
        return self.state, self.events

    def visit(self, node):
        if isinstance(node, PlayerNode):
            self.log(f"Configuring Player: {node.props}")
            # Preserve existing position if merging, or default to 100, 300
            start_x = self.state.player.x if self.state.player else 100
            start_y = self.state.player.y if self.state.player else 300
            
            self.state.player = Player(
                start_x, start_y,
                node.props.get("health", 100),
                node.props.get("speed", 5)
            )

        elif isinstance(node, EnemyNode):
            self.log(f"Configuring Enemy Defaults: {node.props}")
            self.enemy_defaults = node.props

        elif isinstance(node, LevelNode):
            self.log(f"Loading Level Config: {node.props}")
            self.level_config = node.props
            # IMPORTANT: Save level props to state so Engine can read ID/Background
            self.state.level = node.props 

        elif isinstance(node, EventNode):
            self.log(f"Registering Event: {node.name}")
            self.events[node.name] = node.body

    def apply_level_config(self):
        count = self.level_config.get("enemy_count", 3)
        speed = self.level_config.get("enemy_speed", 2)
        health = self.enemy_defaults.get("health", 30)
        
        self.log(f"Spawning {count} enemies (HP: {health}, SPD: {speed})")

        self.state.enemies.clear()

        for i in range(count):
            # Stagger spawn positions
            self.state.enemies.append(
                Enemy(500 + (i % 3) * 60, 100 + (i // 3) * 60, health, speed)
            )

        if "player_health" in self.level_config and self.state.player:
            new_hp = self.level_config["player_health"]
            self.log(f"Overriding Player Health to {new_hp}")
            self.state.player.health = new_hp