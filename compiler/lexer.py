from compiler.tokens import TokenType

class Token:
    def __init__(self, type_, value=None, line=0):
        self.type = type_
        self.value = value
        self.line = line

    def __repr__(self):
        # Format: TOKEN(TYPE, value)
        return f"Token({self.type.name}, {self.value})"

class Lexer:
    KEYWORDS = {
        "game": TokenType.GAME,
        "player": TokenType.PLAYER,
        "enemy": TokenType.ENEMY,
        "level": TokenType.LEVEL,
        "event": TokenType.EVENT,
    }

    def __init__(self, text, logger=None):
        self.text = text
        self.pos = 0
        self.line = 1
        self.current_char = text[self.pos] if text else None
        self.logger = logger

    def log(self, input_val, output_token):
        if self.logger:
            # Matches your requested format: "Input: x -> Output: [TOKEN]"
            self.logger.log("LEXER", f"Input: '{input_val}'  -> Output: [{output_token}]")

    def advance(self):
        self.pos += 1
        self.current_char = self.text[self.pos] if self.pos < len(self.text) else None

    def skip_whitespace(self):
        while self.current_char and self.current_char.isspace():
            if self.current_char == "\n":
                self.line += 1
            self.advance()

    def number(self):
        val = ""
        while self.current_char and self.current_char.isdigit():
            val += self.current_char
            self.advance()
        
        token = Token(TokenType.NUMBER, int(val), self.line)
        self.log(val, token)
        return token

    def identifier(self):
        val = ""
        while self.current_char and (self.current_char.isalnum() or self.current_char == "_"):
            val += self.current_char
            self.advance()

        token_type = self.KEYWORDS.get(val, TokenType.IDENTIFIER)
        token = Token(token_type, val, self.line)
        self.log(val, token)
        return token

    def get_next_token(self):
        while self.current_char:
            if self.current_char.isspace():
                self.skip_whitespace()
                continue

            if self.current_char.isalpha():
                return self.identifier()

            if self.current_char.isdigit():
                return self.number()

            # Handle single char tokens
            char = self.current_char
            token = None
            
            if char == "{":
                token = Token(TokenType.LBRACE, "{", self.line)
            elif char == "}":
                token = Token(TokenType.RBRACE, "}", self.line)
            elif char == "=":
                token = Token(TokenType.ASSIGN, "=", self.line)

            if token:
                self.advance()
                self.log(char, token)
                return token

            raise SyntaxError(f"Illegal character '{self.current_char}'")

        return Token(TokenType.EOF, None, self.line)