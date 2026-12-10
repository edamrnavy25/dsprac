"""Q14: Implement a priority queue and perform insertion and deletion operations."""

import heapq


class PriorityQueue:
    """Min-priority queue (smaller priority number = served first)."""

    def __init__(self) -> None:
        self._heap: list[tuple[int, int, str]] = []
        self._counter = 0

    def is_empty(self) -> bool:
        """Return True if the priority queue is empty."""
        return len(self._heap) == 0

    def insert(self, item: str, priority: int) -> None:
        """Insert an item with the given integer priority."""
        heapq.heappush(self._heap, (priority, self._counter, item))
        self._counter += 1

    def delete(self) -> tuple[int, str]:
        """Remove and return (priority, item) with the highest priority (lowest key)."""
        if self.is_empty():
            raise IndexError("Priority Queue Underflow: queue is empty")
        priority, _, item = heapq.heappop(self._heap)
        return priority, item

    def display(self) -> list[tuple[int, str]]:
        """Return all (priority, item) pairs in priority order without modifying the queue."""
        return [(p, item) for p, _, item in sorted(self._heap)]


def main() -> None:
    pq = PriorityQueue()
    pq.insert("Low priority task", 3)
    pq.insert("Urgent bug fix", 1)
    pq.insert("Regular task", 2)
    pq.insert("Second urgent task", 1)

    print("Priority Queue (sorted view):", pq.display())
    while not pq.is_empty():
        priority, task = pq.delete()
        print(f"Deleted -> priority={priority}, item={task!r}")


if __name__ == "__main__":
    main()
