"""Q2: Implement Linear Search and Binary Search and compare their results."""


def linear_search(arr: list[int], target: int) -> tuple[int, int]:
    """Search target sequentially. Returns (index_or_-1, comparisons)."""
    comparisons = 0
    for i, val in enumerate(arr):
        comparisons += 1
        if val == target:
            return i, comparisons
    return -1, comparisons


def binary_search(arr: list[int], target: int) -> tuple[int, int]:
    """Search target in a sorted array. Returns (index_or_-1, comparisons)."""
    low, high = 0, len(arr) - 1
    comparisons = 0

    while low <= high:
        mid = (low + high) // 2
        comparisons += 1
        if arr[mid] == target:
            return mid, comparisons
        if arr[mid] < target:
            low = mid + 1
        else:
            high = mid - 1

    return -1, comparisons


def compare_searches(arr: list[int], target: int) -> None:
    """Run both searches on a sorted array and display comparison results."""
    lin_idx, lin_cmp = linear_search(arr, target)
    bin_idx, bin_cmp = binary_search(arr, target)

    print(f"Array: {arr} | Target: {target}")
    print(f"  Linear Search -> index: {lin_idx}, comparisons: {lin_cmp}")
    print(f"  Binary Search -> index: {bin_idx}, comparisons: {bin_cmp}")
    print(f"  Results match: {lin_idx == bin_idx}")


def main() -> None:
    data = [5, 12, 18, 23, 31, 42, 56, 67, 78, 90]
    compare_searches(data, 67)
    compare_searches(data, 20)


if __name__ == "__main__":
    main()
