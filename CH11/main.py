"""
Lab: "Write It Down Once" -- Dynamic Programming

Part 1: Measure the waste with recursive knapsack and a call counter.
Part 2: Fill a grid with bottom-up dynamic programming.
Part 3: Find a longest common substring and subsequence.
"""


# Part 1: Measure the waste
def naive_knapsack(items, capacity, index, counter):
    """Return the best value and count every recursive call."""
    counter[0] += 1

    if index >= len(items) or capacity <= 0:
        return 0

    skip_value = naive_knapsack(items, capacity, index + 1, counter)
    weight, value = items[index]
    if weight > capacity:
        return skip_value

    take_value = value + naive_knapsack(
        items, capacity - weight, index + 1, counter
    )
    return max(skip_value, take_value)


# Part 2: Fill the grid instead
def dp_knapsack(items, capacity):
    """Return the completed knapsack grid and its best value."""
    # grid[i][j] is the best value we can carry using the first i items
    # with a weight limit of j.
    rows = len(items) + 1
    cols = capacity + 1
    grid = [[0 for _ in range(cols)] for _ in range(rows)]

    for i in range(1, rows):
        weight, value = items[i - 1]
        for j in range(1, cols):
            skip_value = grid[i - 1][j]
            if weight <= j:
                take_value = value + grid[i - 1][j - weight]
                grid[i][j] = max(skip_value, take_value)
            else:
                grid[i][j] = skip_value

    best_value = grid[rows - 1][cols - 1]
    return grid, best_value


def print_grid(grid):
    """Print each row of the grid."""
    for row_index, row in enumerate(grid):
        print(f"row {row_index}: {row}")


# Part 3: Point the same technique somewhere else
def longest_common_substring(a, b):
    """Return the longest matching group of consecutive letters."""
    grid = [[0 for _ in range(len(b) + 1)] for _ in range(len(a) + 1)]
    max_length = 0
    end_position = 0

    for i in range(1, len(a) + 1):
        for j in range(1, len(b) + 1):
            if a[i - 1] == b[j - 1]:
                grid[i][j] = grid[i - 1][j - 1] + 1
                if grid[i][j] > max_length:
                    max_length = grid[i][j]
                    end_position = i
            else:
                grid[i][j] = 0

    return a[end_position - max_length:end_position]


def longest_common_subsequence(a, b):
    """Return the longest matching sequence, allowing skipped letters."""
    grid = [[0 for _ in range(len(b) + 1)] for _ in range(len(a) + 1)]

    for i in range(1, len(a) + 1):
        for j in range(1, len(b) + 1):
            if a[i - 1] == b[j - 1]:
                grid[i][j] = grid[i - 1][j - 1] + 1
            else:
                grid[i][j] = max(grid[i - 1][j], grid[i][j - 1])

    letters = []
    i = len(a)
    j = len(b)
    while i > 0 and j > 0:
        if a[i - 1] == b[j - 1]:
            letters.append(a[i - 1])
            i -= 1
            j -= 1
        elif grid[i - 1][j] >= grid[i][j - 1]:
            i -= 1
        else:
            j -= 1

    letters.reverse()
    return "".join(letters)


if __name__ == "__main__":
    items = [
        (2, 3), (3, 4), (4, 5), (5, 6), (9, 10),
        (1, 1), (6, 7), (7, 8), (8, 9), (10, 11),
        (2, 2), (3, 3), (4, 4), (5, 5), (6, 6),
        (7, 7), (8, 8), (9, 9), (10, 10), (1, 2),
    ]
    capacity = 50
      
    print("Part 1: Measure the waste")
    for n in [3, 10, 18]:
        subset = items[:n]
        counter = [0]
        naive_knapsack(subset, capacity, 0, counter)
        print(n)
        print(counter[0])

    # Each added item can create two choices, so calls roughly double.
    # Items that do not fit stop some branches from growing.
    print(
        "The call count grows quickly because each item can create two choices: "
        "take it or skip it. It roughly doubles with each added item when "
        "both choices are possible. The weight limit cuts off some choices."
    )

    print("Part 2: Fill the grid instead")
    comparison_items = items[:18]
    comparison_counter = [0]
    naive_knapsack(comparison_items, capacity, 0, comparison_counter)

    grid, best_value = dp_knapsack(comparison_items, capacity)
    print_grid(grid)
    print(best_value)

    num_cells = (len(comparison_items) + 1) * (capacity + 1)
    print(comparison_counter[0])
    print(num_cells)
    print(
        f"For the same 18 items: {comparison_counter[0]} naive calls "
        f"compared with {num_cells} DP grid cells."
    )

    print("Part 3: Point the same technique somewhere else")
    word_a = "hish"
    word_b = "fish"
    word_c = "vista"

    substring_ab = longest_common_substring(word_a, word_b)
    subsequence_ab = longest_common_subsequence(word_a, word_b)
    print(substring_ab)
    print(subsequence_ab)

    substring_ac = longest_common_substring(word_a, word_c)
    subsequence_ac = longest_common_subsequence(word_a, word_c)
    print(substring_ac)
    print(subsequence_ac)

    # Both given pairs have the same answer for substring and subsequence.
    # In other pairs, the answers can differ because a substring must stay
    # together, while a subsequence can skip letters and keep their order.
    # For example, abc and ac share subsequence ac but no two-letter substring.
    print(
        "A substring needs matching letters to stay together. "
        "A subsequence can skip letters, so the results can be different. "
        "These example pairs happen to give the same result for both."
    )

    # Reflection 1: The problem must break into smaller problems whose
    # answers help us build the best final answer. The same smaller problems
    # must come up again so saving their answers is useful. Each grid cell
    # must use answers that are already known, so we can fill it once.
    # For knapsack, an item's weight and value must not change because of
    # which other items we choose.
    #
    # Reflection 2: Spell-check suggestions can use dynamic programming to
    # compare a typed word with possible correct words. A grid stores the
    # fewest edits needed to match smaller parts of the words. This helps
    # find close matches without solving the same smaller problems again.
