"""
Lab Exercise: Selection Sort
Course: Introduction to Algorithms
Reference: Grokking Algorithms, Chapter 2 -- Selection Sort
"""


def find_smallest(arr):
    """
    Return the INDEX of the smallest element in arr.
    """
    smallest_value = arr[0]
    smallest_index = 0

    for i in range(1, len(arr)):
        if arr[i] < smallest_value:
            smallest_value = arr[i]
            smallest_index = i

    return smallest_index


def selection_sort(arr):
    """
    Return a NEW list containing the elements of arr sorted from
    smallest to largest. The original list must NOT be modified.
    """
    arr_copy = arr.copy()
    result = []

    while len(arr_copy) > 0:
        smallest_index = find_smallest(arr_copy)
        smallest_number = arr_copy.pop(smallest_index)
        result.append(smallest_number)

    return result


def rank_artists(plays):
    """
    Return a list of artist names ordered from MOST played to LEAST played.
    """
    artists = list(plays.keys())
    ranked_artists = []

    while len(artists) > 0:
        biggest_index = 0

        for i in range(1, len(artists)):
            if plays[artists[i]] > plays[artists[biggest_index]]:
                biggest_index = i

        ranked_artists.append(artists.pop(biggest_index))

    return ranked_artists


if __name__ == "__main__":
    # ---- Part 1 tests: find_smallest ----
    print(find_smallest([5, 3, 6, 2, 10]))   # expected: 3
    print(find_smallest([1, 2, 3]))          # expected: 0
    print(find_smallest([7]))                # expected: 0

    # ---- Part 2 tests: selection_sort ----
    print(selection_sort([5, 3, 6, 2, 10]))  # expected: [2, 3, 5, 6, 10]
    print(selection_sort([]))                # expected: []
    print(selection_sort([4, 4, 1]))         # expected: [1, 4, 4]

    original = [9, 1, 5]
    selection_sort(original)
    print(original)                          # expected: [9, 1, 5]

    # ---- Part 3 test: rank_artists ----
    plays = {
        "Radiohead": 156,
        "Kishore Kumar": 141,
        "The Black Keys": 35,
        "Neutral Milk Hotel": 94,
        "Beck": 88,
        "The Strokes": 61,
        "Wilco": 111,
    }

    print(rank_artists(plays))
    # expected: ['Radiohead', 'Kishore Kumar', 'Wilco', 'Neutral Milk Hotel',
    #            'Beck', 'The Strokes', 'The Black Keys']


# ---- Part 4: Analysis Questions ----
# 1. The overall running time is O(n^2), because find_smallest checks the
#    list and selection_sort has to call it many times.
#
# 2. It is still written as O(n^2) because Big O does not care about
#    constants. So even if it is 1/2 * n^2, we just write O(n^2).
#
# 3. The pop from the middle of a list is O(n), because the other items
#    may have to move over. It does not really change the final Big O,
#    because selection sort is already O(n^2).