"""Q10: Perform insertion and deletion operations in a circular linked list."""


class CNode:
    """Node of a circular singly linked list."""

    def __init__(self, data: int) -> None:
        self.data = data
        self.next: CNode | None = None


class CircularLinkedList:
    """Circular singly linked list using a tail pointer (tail.next is head)."""

    def __init__(self, values: list[int] | None = None) -> None:
        self.tail: CNode | None = None
        if values:
            for val in values:
                self.insert_at_end(val)

    def insert_at_beginning(self, data: int) -> None:
        """Insert a node at the beginning of the circular list."""
        new_node = CNode(data)
        if self.tail is None:
            new_node.next = new_node
            self.tail = new_node
            return
        new_node.next = self.tail.next
        self.tail.next = new_node

    def insert_at_end(self, data: int) -> None:
        """Insert a node at the end of the circular list."""
        self.insert_at_beginning(data)
        self.tail = self.tail.next  # new node becomes the new tail

    def delete_from_beginning(self) -> int:
        """Delete and return the first node's value."""
        if self.tail is None:
            raise IndexError("Cannot delete from an empty circular list")
        head = self.tail.next
        assert head is not None
        val = head.data
        if head is self.tail:
            self.tail = None
        else:
            self.tail.next = head.next
        return val

    def delete_from_end(self) -> int:
        """Delete and return the last node's value."""
        if self.tail is None:
            raise IndexError("Cannot delete from an empty circular list")
        head = self.tail.next
        assert head is not None
        if head is self.tail:
            val = self.tail.data
            self.tail = None
            return val

        curr = head
        while curr.next is not self.tail:
            assert curr.next is not None
            curr = curr.next
        val = self.tail.data
        curr.next = head
        self.tail = curr
        return val

    def delete_value(self, target: int) -> bool:
        """Delete the first node matching target. Return True if deleted."""
        if self.tail is None:
            return False
        prev = self.tail
        curr = self.tail.next
        assert curr is not None

        while True:
            if curr.data == target:
                if curr is prev:  # only one node
                    self.tail = None
                else:
                    prev.next = curr.next
                    if curr is self.tail:
                        self.tail = prev
                return True
            prev = curr
            assert curr.next is not None
            curr = curr.next
            if curr is self.tail.next:
                break
        return False

    def to_list(self) -> list[int]:
        """Return node values starting from head."""
        if self.tail is None:
            return []
        result: list[int] = []
        head = self.tail.next
        curr = head
        while curr is not None:
            result.append(curr.data)
            curr = curr.next
            if curr is head:
                break
        return result

    def display(self) -> str:
        """Return formatted string of circular list elements."""
        items = self.to_list()
        return " -> ".join(str(x) for x in items) + " -> (back to head)" if items else "Empty List"


def main() -> None:
    cll = CircularLinkedList([20, 30])
    print("Initial:               ", cll.display())

    cll.insert_at_beginning(10)
    print("Insert 10 at beginning:", cll.display())

    cll.insert_at_end(40)
    print("Insert 40 at end:      ", cll.display())

    print("Delete beginning:      ", cll.delete_from_beginning(), "|", cll.display())
    print("Delete end:            ", cll.delete_from_end(), "|", cll.display())
    print("Delete value 20:       ", cll.delete_value(20), "|", cll.display())


if __name__ == "__main__":
    main()
