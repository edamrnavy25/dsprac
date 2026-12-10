"""Q11: Implement a stack using a list with push, pop, peek, and display operations."""


class Stack:
    """LIFO stack backed by a Python list."""

    def __init__(self) -> None:
        self._items: list[int] = []

    def is_empty(self) -> bool:
        """Return True if the stack has no elements."""
        return len(self._items) == 0

    def push(self, item: int) -> None:
        """Push an element onto the top of the stack."""
        self._items.append(item)

    def pop(self) -> int:
        """Remove and return the top element of the stack."""
        if self.is_empty():
            raise IndexError("Stack Underflow: cannot pop from an empty stack")
        return self._items.pop()

    def peek(self) -> int:
        """Return the top element without removing it."""
        if self.is_empty():
            raise IndexError("Stack is empty: cannot peek")
        return self._items[-1]

    def display(self) -> list[int]:
        """Return elements from bottom to top."""
        return list(self._items)


def main() -> None:
    stack = Stack()
    for val in (10, 20, 30):
        stack.push(val)
        print(f"Pushed {val} -> Stack (bottom to top):", stack.display())

    print("Peek top:", stack.peek())
    print("Popped:  ", stack.pop(), "-> Stack:", stack.display())
    print("Popped:  ", stack.pop(), "-> Stack:", stack.display())


if __name__ == "__main__":
    main()
