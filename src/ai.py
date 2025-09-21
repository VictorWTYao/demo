def greet(name: str) -> str:
    """Return a greeting for name."""
    return f"Hello, {name}! This is your demo AI script."


def add(a: int, b: int) -> int:
    """Return the sum of two integers."""
    return a + b


if __name__ == "__main__":
    print(greet("Developer"))
    print("2 + 3 =", add(2, 3))