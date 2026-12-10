"""Q7: Delete a node from beginning, end, and specified position in a singly linked list."""


class Node:
    """Node of a singly linked list."""

    def __init__(self, data: int) -> None:
        self.data = data
        self.next: Node | None = None


class SinglyLinkedList:
    """Singly linked list supporting deletion from beginning, end, and position."""

    def __init__(self, values: list[int] | None = None) -> None:
        self.head: Node | None = None
        if values:
            for val in values:
                self.append(val)

    def append(self, data: int) -> None:
        """Append a node to the end of the list."""
        new_node = Node(data)
        if self.head is None:
            self.head = new_node
            return
        curr = self.head
        while curr.next is not None:
            curr = curr.next
        curr.next = new_node

    def delete_from_beginning(self) -> int:
        """Delete and return the first node's value."""
        if self.head is None:
            raise IndexError("Cannot delete from an empty list")
        val = self.head.data
        self.head = self.head.next
        return val

    def delete_from_end(self) -> int:
        """Delete and return the last node's value."""
        if self.head is None:
            raise IndexError("Cannot delete from an empty list")
        if self.head.next is None:
            val = self.head.data
            self.head = None
            return val

        curr = self.head
        while curr.next is not None and curr.next.next is not None:
            curr = curr.next
        assert curr.next is not None
        val = curr.next.data
        curr.next = None
        return val

    def delete_at_position(self, position: int) -> int:
        """Delete and return the node value at a 1-based position."""
        if self.head is None:
            raise IndexError("Cannot delete from an empty list")
        if position < 1:
            raise IndexError("Position must be >= 1")
        if position == 1:
            return self.delete_from_beginning()

        curr = self.head
        for _ in range(position - 2):
            if curr.next is None:
                raise IndexError(f"Position {position} is out of bounds")
            curr = curr.next

        if curr.next is None:
            raise IndexError(f"Position {position} is out of bounds")

        val = curr.next.data
        curr.next = curr.next.next
        return val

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
    sll = SinglyLinkedList([10, 20, 30, 40, 50, 60])
    print("Initial:                  ", sll.display())

    print("Deleted from beginning:   ", sll.delete_from_beginning(), "|", sll.display())
    print("Deleted from end:         ", sll.delete_from_end(), "|", sll.display())
    print("Deleted at position 2:    ", sll.delete_at_position(2), "|", sll.display())


if __name__ == "__main__":
    main()
