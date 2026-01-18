from compiler.tokens import TokenType
from compiler.ast_nodes import *

class Parser:
    def __init__(self, lexer, logger=None):
        self.lexer = lexer
        self.logger = logger
        self.current_token = lexer.get_next_token()

    def log_node(self, node):
        if self.logger:
            # Matches your requested format: "Output: AST Node object"
            if hasattr(node, 'props'):
                content = node.props
            elif hasattr(node, 'body'):
                content = node.body
            elif hasattr(node, 'blocks'):
                content = f"{len(node.blocks)} blocks"
            else:
                content = "..."
                
            self.logger.log("PARSER", f"Output: {type(node).__name__}({content})")

    def eat(self, token_type):
        if self.current_token.type == token_type:
            self.current_token = self.lexer.get_next_token()
        else:
            print(f"[SYNTAX ERROR] Expected {token_type}, got {self.current_token.type}")
            self.current_token = self.lexer.get_next_token()

    def parse(self):
        return self.game_block()

    def game_block(self):
        self.eat(TokenType.GAME)
        self.eat(TokenType.LBRACE)

        blocks = []
        while self.current_token.type in (TokenType.PLAYER, TokenType.ENEMY, TokenType.LEVEL, TokenType.EVENT):
            blocks.append(self.block())

        self.eat(TokenType.RBRACE)
        return GameNode(blocks)

    def block(self):
        if self.current_token.type == TokenType.PLAYER:
            return self.player_block()
        if self.current_token.type == TokenType.ENEMY:
            return self.enemy_block()
        if self.current_token.type == TokenType.LEVEL:
            return self.level_block()
        return self.event_block()

    def player_block(self):
        self.eat(TokenType.PLAYER)
        self.eat(TokenType.LBRACE)
        props = self.statement_list()
        self.eat(TokenType.RBRACE)
        
        node = PlayerNode(props)
        self.log_node(node)
        return node

    def enemy_block(self):
        self.eat(TokenType.ENEMY)
        self.eat(TokenType.LBRACE)
        props = self.statement_list()
        self.eat(TokenType.RBRACE)
        
        node = EnemyNode(props)
        self.log_node(node)
        return node

    def level_block(self):
        self.eat(TokenType.LEVEL)
        self.eat(TokenType.LBRACE)
        props = self.statement_list()
        self.eat(TokenType.RBRACE)
        
        node = LevelNode(props)
        self.log_node(node)
        return node

    def event_block(self):
        self.eat(TokenType.EVENT)
        name = self.current_token.value
        self.eat(TokenType.IDENTIFIER)
        self.eat(TokenType.LBRACE)
        body = self.statement_list()
        self.eat(TokenType.RBRACE)
        
        node = EventNode(name, body)
        self.log_node(node)
        return node

    def statement_list(self):
        props = {}
        while self.current_token.type == TokenType.IDENTIFIER:
            key = self.current_token.value
            self.eat(TokenType.IDENTIFIER)
            self.eat(TokenType.ASSIGN)
            
            val = self.current_token.value
            if self.current_token.type == TokenType.NUMBER:
                self.eat(TokenType.NUMBER)
            elif self.current_token.type == TokenType.IDENTIFIER:
                self.eat(TokenType.IDENTIFIER)
            
            props[key] = val
        return props