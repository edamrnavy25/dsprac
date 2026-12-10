"""Q9: Create and traverse a doubly linked list."""


class DNode:
    """Node of a doubly linked list."""

    def __init__(self, data: int) -> None:
        self.data = data
        self.prev: DNode | None = None
        self.next: DNode | None = None


class DoublyLinkedList:
    """Doubly linked list supporting forward and backward traversal."""

    def __init__(self, values: list[int] | None = None) -> None:
        self.head: DNode | None = None
        self.tail: DNode | None = None
        if values:
            for val in values:
                self.append(val)

    def append(self, data: int) -> None:
        """Append a node to the end of the doubly linked list."""
        new_node = DNode(data)
        if self.head is None:
            self.head = self.tail = new_node
            return
        assert self.tail is not None
        new_node.prev = self.tail
        self.tail.next = new_node
        self.tail = new_node

    def traverse_forward(self) -> list[int]:
        """Return elements from head to tail."""
        result: list[int] = []
        curr = self.head
        while curr is not None:
            result.append(curr.data)
            curr = curr.next
        return result

    def traverse_backward(self) -> list[int]:
        """Return elements from tail to head."""
        result: list[int] = []
        curr = self.tail
        while curr is not None:
            result.append(curr.data)
            curr = curr.prev
        return result


def main() -> None:
    dll = DoublyLinkedList([10, 20, 30, 40, 50])
    print("Forward traversal: ", " <-> ".join(map(str, dll.traverse_forward())))
    print("Backward traversal:", " <-> ".join(map(str, dll.traverse_backward())))


if __name__ == "__main__":
    main()
