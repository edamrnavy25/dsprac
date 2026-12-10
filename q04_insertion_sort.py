"""Q4: Implement Insertion Sort and arrange the given elements in ascending order."""


def insertion_sort(arr: list[int]) -> list[int]:
    """Return a new list sorted in ascending order using Insertion Sort."""
    result = list(arr)
    for i in range(1, len(result)):
        key = result[i]
        j = i - 1
        while j >= 0 and result[j] > key:
            result[j + 1] = result[j]
            j -= 1
        result[j + 1] = key
    return result


def main() -> None:
    data = [29, 10, 14, 37, 13, 5]
    print("Original elements:", data)
    print("Ascending order:  ", insertion_sort(data))


if __name__ == "__main__":
    main()
