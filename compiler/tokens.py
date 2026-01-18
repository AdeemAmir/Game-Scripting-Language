from enum import Enum, auto

class TokenType(Enum):
    # Keywords
    GAME = auto()
    PLAYER = auto()
    ENEMY = auto()
    LEVEL = auto()
    EVENT = auto()

    # Identifiers & literals
    IDENTIFIER = auto()
    NUMBER = auto()

    # Symbols
    LBRACE = auto()
    RBRACE = auto()
    ASSIGN = auto()

    # Special
    EOF = auto()
