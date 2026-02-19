"""Simple script that generates friendly greeting messages."""

def greet(name: str) -> str:
    return f"Hello, {name}! Great to see you."


if __name__ == "__main__":
    print(greet("Sage"))
    print(greet("Shaun"))
