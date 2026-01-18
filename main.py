from compiler.lexer import Lexer
from compiler.parser import Parser
from compiler.interpreter import Interpreter
from compiler.logger import CompilerLogger
from compiler.ast_nodes import print_ast
from engine.game_engine import GameEngine


LEVEL_SCRIPTS = [
    "scripts/level1.gsl",
    "scripts/level2.gsl",
    "scripts/level3.gsl",
]

COMMON_SCRIPTS = [
    "scripts/player.gsl",
    "scripts/enemy.gsl",
    "scripts/events.gsl",
]

current_level = 0

def compile_level(level_index):
    logger = CompilerLogger(enabled=True)
    ast_list = []

    print(f"\n=== COMPILING LEVEL {level_index + 1} ===")

    for script in COMMON_SCRIPTS + [LEVEL_SCRIPTS[level_index]]:
        try:
            with open(script) as f:
                source = f.read()
        except FileNotFoundError:
            print(f"Error: Could not find script {script}")
            continue

        lexer = Lexer(source, logger)
        parser = Parser(lexer, logger)
        ast = parser.parse()
        ast_list.append(ast)
        
        # PRINT THE AST HERE
        print(f"\n--- AST for {script} ---")
        print_ast(ast)

    interpreter = Interpreter(logger)
    state, events = interpreter.interpret(ast_list)

    return state, events, logger.logs


def load_next_level():
    global current_level
    current_level += 1

    if current_level >= len(LEVEL_SCRIPTS):
        return None  # Signal game completion

    return compile_level(current_level)


def main():
    global current_level
    current_level = 0

    state, events, logs = compile_level(current_level)

    engine = GameEngine(
        state,
        events,
        load_next_level,
        compile_logs=logs
    )

    engine.run()


if __name__ == "__main__":
    main()