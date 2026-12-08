"""
DSA Practical 11: Bubble Sort
"""


def bubble_sort(arr, ascending=True, show_passes=True):
    """
    Sort a list in-place using Bubble Sort with early-termination optimization.
    Returns (sorted_list, total_comparisons, total_swaps).
    """
    data = list(arr)
    n = len(data)
    comparisons = 0
    swaps = 0

    for i in range(n - 1):
        swapped = False
        for j in range(0, n - 1 - i):
            comparisons += 1
            should_swap = (
                data[j] > data[j + 1] if ascending else data[j] < data[j + 1]
            )
            if should_swap:
                data[j], data[j + 1] = data[j + 1], data[j]
                swaps += 1
                swapped = True

        if show_passes:
            print(f"Pass {i + 1}: {data}")

        if not swapped:
            if show_passes:
                print("Array is already sorted; stopping early.")
            break

    return data, comparisons, swaps


def main():
    raw = input("Enter numbers separated by spaces [64 34 25 12 22 11 90]: ").strip()

    try:
        arr = [int(x) for x in raw.split()] if raw else [64, 34, 25, 12, 22, 11, 90]
    except ValueError:
        print("Invalid input. Please enter space-separated integers.")
        return

    order = input("Sort order - (1) Ascending or (2) Descending [1]: ").strip()
    ascending = (order != "2")

    print(f"\nOriginal Array: {arr}")
    sorted_arr, comparisons, swaps = bubble_sort(arr, ascending=ascending, show_passes=True)
    print(f"\nSorted Array  : {sorted_arr}")
    print(f"Comparisons   : {comparisons} | Swaps: {swaps}")


if __name__ == "__main__":
    main()
