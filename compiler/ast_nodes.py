class ASTNode:
    pass


class GameNode(ASTNode):
    def __init__(self, blocks):
        self.blocks = blocks


class PlayerNode(ASTNode):
    def __init__(self, props):
        self.props = props


class EnemyNode(ASTNode):
    def __init__(self, props):
        self.props = props


class LevelNode(ASTNode):
    def __init__(self, props):
        self.props = props


class EventNode(ASTNode):
    def __init__(self, name, body):
        self.name = name
        self.body = body

def print_ast(node, indent=0):
    prefix = " " * indent
    print(f"{prefix}{type(node).__name__}")

    if hasattr(node, "props"):
        for k, v in node.props.items():
            print(f"{prefix}  {k}: {v}")

    if hasattr(node, "blocks"):
        for b in node.blocks:
            print_ast(b, indent + 2)
