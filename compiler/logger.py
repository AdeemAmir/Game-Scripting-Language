class CompilerLogger:
    def __init__(self, enabled=True):
        self.enabled = enabled
        self.logs = []

    def log(self, tag, message):
        entry = f"[{tag}] {message}"
        self.logs.append(entry)

        if self.enabled:
            print(entry)

    def clear(self):
        self.logs.clear()
