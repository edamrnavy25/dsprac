"""Q5: Create a singly linked list and display all its nodes."""


class Node:
    """Node of a singly linked list."""

    def __init__(self, data: int) -> None:
        self.data = data
        self.next: Node | None = None


class SinglyLinkedList:
    """Singly linked list supporting creation and display."""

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
        if not items:
            return "Empty List"
        return " -> ".join(str(x) for x in items) + " -> None"


def main() -> None:
    sll = SinglyLinkedList([10, 20, 30, 40, 50])
    print("Singly Linked List:", sll.display())


if __name__ == "__main__":
    main()
