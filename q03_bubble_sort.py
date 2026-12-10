"""Q3: Implement Bubble Sort and display the array after each pass."""


def bubble_sort(arr: list[int], verbose: bool = True) -> list[int]:
    """Sort a copy of arr in ascending order using Bubble Sort."""
    result = list(arr)
    n = len(result)

    for i in range(n - 1):
        swapped = False
        for j in range(n - 1 - i):
            if result[j] > result[j + 1]:
                result[j], result[j + 1] = result[j + 1], result[j]
                swapped = True
        if verbose:
            print(f"After pass {i + 1}: {result}")
        if not swapped:
            break

    return result


def main() -> None:
    data = [64, 34, 25, 12, 22, 11, 90]
    print("Original array:", data)
    sorted_data = bubble_sort(data, verbose=True)
    print("Sorted array:  ", sorted_data)


if __name__ == "__main__":
    main()
