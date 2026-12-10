"""Q8: Reverse a singly linked list."""


class Node:
    """Node of a singly linked list."""

    def __init__(self, data: int) -> None:
        self.data = data
        self.next: Node | None = None


class SinglyLinkedList:
    """Singly linked list with in-place reversal."""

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

    def reverse(self) -> None:
        """Reverse the linked list in place using three pointers."""
        prev: Node | None = None
        curr = self.head
        while curr is not None:
            nxt = curr.next
            curr.next = prev
            prev = curr
            curr = nxt
        self.head = prev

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
    sll = SinglyLinkedList([1, 2, 3, 4, 5])
    print("Original:", sll.display())
    sll.reverse()
    print("Reversed:", sll.display())


if __name__ == "__main__":
    main()
