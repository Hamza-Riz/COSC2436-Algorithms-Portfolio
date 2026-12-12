"""
Pivot Points -- Building and Benchmarking Quicksort
Chapter 4: Divide and Conquer
"""

import time
import random


# ---------------------------------------------------------------------------
# PART 1: Divide & Conquer warm-ups
# ---------------------------------------------------------------------------

def recursive_sum(arr):
    """
    Recursively sum the elements of arr.

    Base case: an empty list has a sum of 0.
    Recursive case: add the first number to the sum of the rest.
    """
    if not arr:
        return 0
    return arr[0] + recursive_sum(arr[1:])


def recursive_count(arr):
    """
    Recursively count the number of elements in arr.

    Base case: an empty list has 0 items.
    Recursive case: count 1 item, then count the rest.
    """
    if not arr:
        return 0
    return 1 + recursive_count(arr[1:])


def recursive_max(arr):
    """
    Recursively find the maximum value in arr.

    Error case: an empty list has no maximum -- raise ValueError.
    Base case: if there is only one item, return it.
    Recursive case: compare the first item with the biggest item in the rest.
    """
    if not arr:
        raise ValueError("Cannot find the maximum of an empty list")

    if len(arr) == 1:
        return arr[0]

    max_of_rest = recursive_max(arr[1:])
    if arr[0] > max_of_rest:
        return arr[0]
    return max_of_rest


def binary_search_recursive(arr, target):
    """
    Recursively search for target in a SORTED list arr.
    Return the index of target if found, else -1.

    Base cases: return -1 if there is nothing left to search, or return mid
    if the target is found.
    Recursive case: search the left or right half.
    """
    def helper(low, high):
        if low > high:
            return -1

        mid = (low + high) // 2

        if arr[mid] == target:
            return mid
        if target < arr[mid]:
            return helper(low, mid - 1)
        return helper(mid + 1, high)

    return helper(0, len(arr) - 1)


# ---------------------------------------------------------------------------
# PART 2: Quicksort
# ---------------------------------------------------------------------------

def quicksort(array, pivot_strategy="first"):
    """
    Sort array using quicksort and return a new list.

    Base case: a list with 0 or 1 items is already sorted.
    Recursive case: pick a pivot, split the other numbers into two lists,
    sort those lists, and put them together.
    """
    if pivot_strategy not in ("first", "random", "middle"):
        raise ValueError(f"Unknown pivot strategy: {pivot_strategy}")

    if len(array) < 2:
        return list(array)

    if pivot_strategy == "first":
        pivot_index = 0
    elif pivot_strategy == "random":
        pivot_index = random.randrange(len(array))
    else:
        pivot_index = len(array) // 2

    pivot = array[pivot_index]
    rest = array[:pivot_index] + array[pivot_index + 1:]

    less = []
    greater_or_equal = []

    for value in rest:
        if value < pivot:
            less.append(value)
        else:
            greater_or_equal.append(value)

    return quicksort(less, pivot_strategy) + [pivot] + quicksort(greater_or_equal, pivot_strategy)


# ---------------------------------------------------------------------------
# PART 3: Benchmark
# ---------------------------------------------------------------------------

def measure_time(arr, pivot_strategy):
    """Time quicksort and return None if it reaches the recursion limit."""
    start = time.perf_counter()

    try:
        result = quicksort(list(arr), pivot_strategy)
    except RecursionError:
        return None

    elapsed = time.perf_counter() - start

    if result != sorted(arr):
        raise RuntimeError("Quicksort returned an incorrect result")

    return elapsed


def run_benchmark(unsorted_list, sorted_list, reverse_sorted_list):
    """Print the time for each input shape and pivot strategy."""
    input_shapes = {
        "unsorted": unsorted_list,
        "sorted": sorted_list,
        "reverse sorted": reverse_sorted_list,
    }
    pivot_strategies = ["first", "random"]

    print(f"{'Shape':<16} {'Strategy':<10} Result")

    for shape_name, data in input_shapes.items():
        for strategy in pivot_strategies:
            elapsed = measure_time(data, strategy)

            if elapsed is None:
                result_text = "RecursionError"
            else:
                result_text = f"{elapsed:.6f} s"

            print(f"{shape_name:<16} {strategy:<10} {result_text}")


# ---------------------------------------------------------------------------
# Entry point
# ---------------------------------------------------------------------------

def main():
    # Seeded so the random pivot and the shuffled list are reproducible for
    # everyone in the class.
    random.seed(42)

    sample_numbers = [4, 7, 1, 9, 3, 8, 2, 6, 5, 10, 0, -3]

    print("Part 1: Divide & Conquer warm-ups")
    print("recursive_sum:", recursive_sum(sample_numbers))
    print("recursive_count:", recursive_count(sample_numbers))
    print("recursive_max:", recursive_max(sample_numbers))

    sorted_sample = sorted(sample_numbers)

    print(
        "binary_search_recursive (target=8):",
        binary_search_recursive(sorted_sample, 8),
    )
    print(
        "binary_search_recursive (target=99):",
        binary_search_recursive(sorted_sample, 99),
    )

    print("\nPart 2: Quicksort")
    print("first pivot:", quicksort(sample_numbers, "first"))
    print("random pivot:", quicksort(sample_numbers, "random"))
    print("middle pivot:", quicksort(sample_numbers, "middle"))

    print("\nPart 3: Benchmark")

    # All three shapes hold the SAME values in different orders, so any timing
    # difference comes from the ordering and the pivot rule -- nothing else.
    n = 1000

    sorted_list = list(range(n))
    reverse_sorted_list = list(reversed(sorted_list))
    unsorted_list = sorted_list.copy()
    random.shuffle(unsorted_list)

    run_benchmark(
        unsorted_list,
        sorted_list,
        reverse_sorted_list,
    )


if __name__ == "__main__":
    main()