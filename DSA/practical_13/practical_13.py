"""
DSA Practical 13: Insertion Sort
"""


def insertion_sort(arr, ascending=True, show_passes=True):
    """
    Sort a list using Insertion Sort.
    Returns (sorted_list, total_comparisons, total_shifts).
    """
    data = list(arr)
    comparisons = 0
    shifts = 0

    for i in range(1, len(data)):
        key = data[i]
        j = i - 1

        while j >= 0:
            comparisons += 1
            should_shift = (data[j] > key) if ascending else (data[j] < key)
            if should_shift:
                data[j + 1] = data[j]
                shifts += 1
                j -= 1
            else:
                break

        data[j + 1] = key
        if show_passes:
            print(f"Pass {i} (inserted {key}): {data}")

    return data, comparisons, shifts


def main():
    raw = input("Enter numbers separated by spaces [12 11 13 5 6]: ").strip()

    try:
        arr = [int(x) for x in raw.split()] if raw else [12, 11, 13, 5, 6]
    except ValueError:
        print("Invalid input. Please enter space-separated integers.")
        return

    order = input("Sort order - (1) Ascending or (2) Descending [1]: ").strip()
    ascending = (order != "2")

    print(f"\nOriginal Array: {arr}")
    sorted_arr, comparisons, shifts = insertion_sort(arr, ascending=ascending, show_passes=True)
    print(f"\nSorted Array  : {sorted_arr}")
    print(f"Comparisons   : {comparisons} | Shifts: {shifts}")


if __name__ == "__main__":
    main()
