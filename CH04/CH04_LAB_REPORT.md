# Chapter 4 — Quicksort

[Program](main.py) · [Portfolio](../README.md)

## Test Results

All three ways of picking a pivot put the same 12 numbers in order. I then timed the sorts with 1,000 numbers in three different orders. These times are from one run and can change.

### Benchmark

```text
Shape            Strategy   Result
unsorted         first      0.000808 s
unsorted         random     0.001833 s
sorted           first      RecursionError
sorted           random     0.001233 s
reverse sorted   first      RecursionError
reverse sorted   random     0.000805 s
```

Picking the first number worked on the shuffled list. On both ordered lists, each split left one side empty until Python raised a `RecursionError`. The program caught both errors, and the random pivot worked on all three lists.

<details>
<summary>Full output, including the recursive functions and sample sorts</summary>

```text
Part 1: Divide & Conquer warm-ups
recursive_sum: 52
recursive_count: 12
recursive_max: 10
binary_search_recursive (target=8): 9
binary_search_recursive (target=99): -1

Part 2: Quicksort
first pivot: [-3, 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
random pivot: [-3, 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
middle pivot: [-3, 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

Part 3: Benchmark
Shape            Strategy   Result
unsorted         first      0.000808 s
unsorted         random     0.001833 s
sorted           first      RecursionError
sorted           random     0.001233 s
reverse sorted   first      RecursionError
reverse sorted   random     0.000805 s
```

</details>

## Reflection Questions

1. **Explain quicksort to someone who has never programmed.**

   I pick one paper from a stack and use the last name on it as the pivot. Earlier names go on the left and later names go on the right. I repeat this with each smaller stack until the papers are in order.

2. **A random pivot usually avoids the worst case. Why does randomness help here?**

   Picking the first number on a sorted list leaves all the other numbers on one side. A random pick makes that less likely to happen over and over. It worked on both ordered lists in my test.

3. **Where does sorting show up in software you actually use?**

   When I look for flights, I sort them by price to see the cheapest ones first. If I want a shorter trip, I sort the same flights by travel time.
