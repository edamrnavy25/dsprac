"""Q13: Implement a circular queue with enqueue, dequeue, and display operations."""


class CircularQueue:
    """Fixed-capacity circular queue using front and rear indices."""

    def __init__(self, capacity: int) -> None:
        if capacity <= 0:
            raise ValueError("Capacity must be positive")
        self.capacity = capacity
        self._queue: list[int | None] = [None] * capacity
        self.front = -1
        self.rear = -1

    def is_empty(self) -> bool:
        """Return True if the queue is empty."""
        return self.front == -1

    def is_full(self) -> bool:
        """Return True if the queue is full."""
        return (self.rear + 1) % self.capacity == self.front

    def enqueue(self, item: int) -> None:
        """Add an element to the rear of the circular queue."""
        if self.is_full():
            raise OverflowError("Circular Queue Overflow: queue is full")
        if self.is_empty():
            self.front = 0
        self.rear = (self.rear + 1) % self.capacity
        self._queue[self.rear] = item

    def dequeue(self) -> int:
        """Remove and return the front element of the circular queue."""
        if self.is_empty():
            raise IndexError("Circular Queue Underflow: queue is empty")
        val = self._queue[self.front]
        assert val is not None
        self._queue[self.front] = None

        if self.front == self.rear:
            self.front = self.rear = -1
        else:
            self.front = (self.front + 1) % self.capacity
        return val

    def display(self) -> list[int]:
        """Return elements from front to rear in queue order."""
        if self.is_empty():
            return []
        result: list[int] = []
        idx = self.front
        while True:
            val = self._queue[idx]
            assert val is not None
            result.append(val)
            if idx == self.rear:
                break
            idx = (idx + 1) % self.capacity
        return result


def main() -> None:
    cq = CircularQueue(4)
    for val in (10, 20, 30, 40):
        cq.enqueue(val)
    print("Queue after enqueues:", cq.display())

    print("Dequeued:", cq.dequeue())
    print("Dequeued:", cq.dequeue())
    print("Queue after dequeues:", cq.display())

    cq.enqueue(50)
    cq.enqueue(60)
    print("Queue after wrap-around enqueues (50, 60):", cq.display())


if __name__ == "__main__":
    main()
