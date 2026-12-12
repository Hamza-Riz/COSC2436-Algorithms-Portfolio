"""
Lab: "Good Enough" -- Greedy Algorithms and Approximation

Three parts:
  Part 1: Greedy gets it exactly right -- classroom scheduling
  Part 2: Greedy gets it wrong -- 0/1 knapsack counterexample
  Part 3: When exact isn't an option -- set covering + subset counting

All data below is hardcoded (no randomness, no file I/O) so results are
reproducible and gradeable.
"""

import itertools


# ---------------------------------------------------------------------------
# Part 1: Greedy gets it exactly right -- classroom scheduling
# ---------------------------------------------------------------------------

def schedule_classes(classes):
    """Return as many non-overlapping classes as possible."""
    # Always pick the class that ends earliest among those that still fit.
    scheduled = []

    for class_info in sorted(classes, key=lambda class_info: class_info[2]):
        if not scheduled or class_info[1] >= scheduled[-1][2]:
            scheduled.append(class_info)

    return scheduled


# ---------------------------------------------------------------------------
# Part 2: Greedy gets it wrong -- the knapsack counterexample
# ---------------------------------------------------------------------------

def greedy_knapsack(items, capacity):
    """Take the most valuable items that fit, one at a time."""
    chosen_items = []
    total_value = 0
    remaining_capacity = capacity

    for item in sorted(items, key=lambda item: item[1], reverse=True):
        name, value, weight = item
        if weight <= remaining_capacity:
            chosen_items.append(item)
            total_value += value
            remaining_capacity -= weight

    return chosen_items, total_value


def brute_force_knapsack(items, capacity):
    """Check every subset and return the best one that fits."""
    best_items = []
    best_value = 0

    for size in range(len(items) + 1):
        for subset in itertools.combinations(items, size):
            total_weight = sum(item[2] for item in subset)
            if total_weight <= capacity:
                total_value = sum(item[1] for item in subset)
                if total_value > best_value:
                    best_items = list(subset)
                    best_value = total_value

    return best_items, best_value


# ---------------------------------------------------------------------------
# Part 3: When exact isn't an option -- set covering
# ---------------------------------------------------------------------------

def greedy_set_cover(states_needed, stations):
    """Pick stations by how many uncovered states they can cover."""
    uncovered = states_needed.copy()
    final_stations = []

    while uncovered:
        best_station = None
        best_covered = set()

        for station, states in stations.items():
            covered = uncovered & states
            if len(covered) > len(best_covered):
                best_station = station
                best_covered = covered

        if best_station is None:
            raise ValueError("The available stations cannot cover every needed state.")

        final_stations.append(best_station)
        uncovered -= best_covered

    return final_stations


def count_subsets(n):
    """Return the number of subsets of n items, including the empty set."""
    return 2 ** n


# ---------------------------------------------------------------------------
# Entry point -- deterministic, hardcoded data from the book's examples
# ---------------------------------------------------------------------------

if __name__ == "__main__":
    # --- Part 1 data: the book's five-class scheduling table ---
    classes = [
        ("Art", 9.0, 10.0),
        ("English", 9.5, 10.5),
        ("Math", 10.0, 11.0),
        ("CS", 10.5, 11.5),
        ("Music", 11.0, 12.0),
    ]

    scheduled = schedule_classes(classes)
    print("Part 1: Scheduled classes")
    print(scheduled)

    # --- Part 2 data: the book's stereo / laptop / guitar knapsack ---
    items = [
        ("stereo", 3000, 4),
        ("laptop", 2000, 3),
        ("guitar", 1500, 1),
    ]
    capacity = 4

    greedy_items, greedy_value = greedy_knapsack(items, capacity)
    print("Part 2: Greedy knapsack choice")
    print(greedy_items)
    print("Part 2: Greedy knapsack value")
    print(greedy_value)

    best_items, best_value = brute_force_knapsack(items, capacity)
    print("Part 2: Brute-force knapsack choice")
    print(best_items)
    print("Part 2: Brute-force knapsack value")
    print(best_value)

    gap = best_value - greedy_value
    print("Part 2: Gap between brute force and greedy")
    print(gap)

    # --- Part 3 data: the book's radio-station set-covering example ---
    states_needed = {"mt", "wa", "or", "id", "nv", "ut", "ca", "az"}
    stations = {
        "kone": {"id", "nv", "ut"},
        "ktwo": {"wa", "id", "mt"},
        "kthree": {"or", "nv", "ca"},
        "kfour": {"nv", "ut"},
        "kfive": {"ca", "az"},
    }

    final_stations = greedy_set_cover(states_needed, stations)
    print("Part 3: Stations chosen, in order")
    print(final_stations)

    small_count = count_subsets(5)
    medium_count = count_subsets(20)
    large_count = count_subsets(100)

    print("Part 3: Exact solver combinations to check for 5 stations")
    print(small_count)
    print("Part 3: Exact solver combinations to check for 20 stations")
    print(medium_count)
    print("Part 3: Exact solver combinations to check for 100 stations")
    print(large_count)

    # --- Reflection prompt ---
    reflection_answer = (
        "In the Huffman tree lab, the greedy step was to merge the two "
        "nodes with the lowest frequencies each time. This gives an "
        "exactly optimal prefix code because it minimizes the total "
        "number of bits needed to encode the symbols."
    )
    print("Reflection")
    print(reflection_answer)
