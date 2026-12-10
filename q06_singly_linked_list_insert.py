"""Q6: Insert a new node at beginning, end, and specified position in a singly linked list."""


class Node:
    """Node of a singly linked list."""

    def __init__(self, data: int) -> None:
        self.data = data
        self.next: Node | None = None


class SinglyLinkedList:
    """Singly linked list supporting insertion at beginning, end, and position."""

    def __init__(self, values: list[int] | None = None) -> None:
        self.head: Node | None = None
        if values:
            for val in values:
                self.insert_at_end(val)

    def insert_at_beginning(self, data: int) -> None:
        """Insert a node at the start of the list."""
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node

    def insert_at_end(self, data: int) -> None:
        """Insert a node at the end of the list."""
        new_node = Node(data)
        if self.head is None:
            self.head = new_node
            return
        curr = self.head
        while curr.next is not None:
            curr = curr.next
        curr.next = new_node

    def insert_at_position(self, data: int, position: int) -> None:
        """Insert a node at a 1-based position."""
        if position < 1:
            raise IndexError("Position must be >= 1")
        if position == 1:
            self.insert_at_beginning(data)
            return

        curr = self.head
        for _ in range(position - 2):
            if curr is None:
                raise IndexError(f"Position {position} is out of bounds")
            curr = curr.next

        if curr is None:
            raise IndexError(f"Position {position} is out of bounds")

        new_node = Node(data)
        new_node.next = curr.next
        curr.next = new_node

    def to_list(self) -> list[int]:
        """Return node values as a Python list."""
        items: list[int] = []
        curr = self.head
        while curr is not None:
            items.append(curr.data)
            curr = curr.next
        return items

    def display(self) -> str:
        """Return formatted string of all nodes."""
        items = self.to_list()
        return " -> ".join(str(x) for x in items) + " -> None" if items else "Empty List"


def main() -> None:
    sll = SinglyLinkedList([20, 30, 40])
    print("Initial:                ", sll.display())

    sll.insert_at_beginning(10)
    print("Insert 10 at beginning: ", sll.display())

    sll.insert_at_end(50)
    print("Insert 50 at end:       ", sll.display())

    sll.insert_at_position(25, 3)
    print("Insert 25 at position 3:", sll.display())


if __name__ == "__main__":
    main()
