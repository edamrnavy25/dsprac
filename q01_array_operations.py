"""Q1: Insertion, deletion, searching, and traversal operations on an array."""


def traverse(arr: list[int]) -> list[int]:
    """Return all elements of the array in order."""
    return list(arr)


def insert_at(arr: list[int], index: int, value: int) -> None:
    """Insert value at the given 0-based index."""
    if index < 0 or index > len(arr):
        raise IndexError(f"Index {index} out of range [0, {len(arr)}]")
    arr.insert(index, value)


def delete_at(arr: list[int], index: int) -> int:
    """Delete and return the element at the given 0-based index."""
    if index < 0 or index >= len(arr):
        raise IndexError(f"Index {index} out of range [0, {len(arr) - 1}]")
    return arr.pop(index)


def search(arr: list[int], target: int) -> int:
    """Return 0-based index of target if found, else -1."""
    for i, val in enumerate(arr):
        if val == target:
            return i
    return -1


def main() -> None:
    arr = [10, 20, 30, 40, 50]
    print("Initial array (traversal):", traverse(arr))

    insert_at(arr, 2, 25)
    print("After inserting 25 at index 2:", traverse(arr))

    removed = delete_at(arr, 4)
    print(f"After deleting index 4 (removed {removed}):", traverse(arr))

    target = 25
    idx = search(arr, target)
    print(f"Search {target}:", f"Found at index {idx}" if idx != -1 else "Not found")

    missing = 99
    idx_missing = search(arr, missing)
    print(f"Search {missing}:", f"Found at index {idx_missing}" if idx_missing != -1 else "Not found")


if __name__ == "__main__":
    main()
