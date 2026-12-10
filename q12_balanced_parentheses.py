"""Q12: Check whether an expression contains balanced parentheses using a stack."""


def is_balanced(expression: str) -> bool:
    """Return True if all (), [], {} brackets in expression are balanced."""
    matching = {")": "(", "]": "[", "}": "{"}
    opening = set(matching.values())
    stack: list[str] = []

    for ch in expression:
        if ch in opening:
            stack.append(ch)
        elif ch in matching:
            if not stack or stack[-1] != matching[ch]:
                return False
            stack.pop()

    return len(stack) == 0


def main() -> None:
    expressions = [
        "{[a + b] * (c - d)}",
        "((a + b) * [c - d)",
        "([)]",
        "((()))",
        ")(",
    ]
    for expr in expressions:
        status = "Balanced" if is_balanced(expr) else "Not Balanced"
        print(f"{expr!r:25} -> {status}")


if __name__ == "__main__":
    main()
