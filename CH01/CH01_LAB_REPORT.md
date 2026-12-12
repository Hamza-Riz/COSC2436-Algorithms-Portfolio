# Chapter 1 — Binary Search and Big O Notation

[Program](main.py) · [Portfolio](../README.md)

## Test Results

### Exercises 1 and 2 — Finding 67

Both searches found 67 at index 9, the tenth spot in the list. Linear search checked 10 numbers. Binary search checked 38 first and found 67 on the second try.

| Search | Index | Comparisons |
| --- | ---: | ---: |
| Linear | 9 | 10 |
| Binary | 9 | 2 |

### Exercises 3 and 5 — Doubling the list size

I searched for `-1` in lists that start at 0. When I doubled the list from 1,024 to 2,048 numbers, the search took one extra step.

| List size | Measured steps for `-1` | Formula `ceil(log2(n)) + 1` |
| ---: | ---: | ---: |
| 128 | 7 | 8 |
| 256 | 8 | 9 |
| 1,024 | 10 | 11 |
| 2,048 | 11 | 12 |

The formula gave one extra step in all four tests. My code picks the lower of the two middle numbers, so the two sides can have different lengths. In a separate test with the numbers 0 to 127, it took 7 steps to rule out `-1` and 8 to rule out `128`.

### Exercise 4 — Comparing growth

| List size | Linear search steps | Binary search steps |
| ---: | ---: | ---: |
| 10 | 10 | 3 |
| 100 | 100 | 6 |
| 1,000 | 1,000 | 9 |
| 10,000 | 10,000 | 13 |
| 100,000 | 100,000 | 16 |
| 1,000,000 | 1,000,000 | 19 |

On the chart, the line for linear search rises quickly and the line for binary search looks almost flat. When the list grew from 100,000 to 1,000,000 numbers, linear search took 900,000 extra steps. Binary search took just 3 more.

<details>
<summary>Full output from python3 main.py</summary>

```text
9
10
9
2
128
7
8
256
8
9
1024
10
11
2048
11
12
10
10
3
100
100
6
1000
1000
9
10000
10000
13
100000
100000
16
1000000
1000000
19
10
11
```

</details>

## Reflection Questions

1. **Explain binary search to someone who has never programmed.**

   I open a phone book in the middle and compare the name there with the one I want. Since the names are in order, I can skip half the book. I repeat this until I find the name or run out of pages.

2. **Doubling the list adds only one step to binary search. Why does that happen?**

   Each guess cuts the list about in half. One guess on a list of 2,048 numbers leaves about 1,024 to check. That’s why my search for `-1` went from 10 steps to 11.

3. **Where does binary search show up in real software?**

   When I skip ahead in a movie, the player can use binary search to find the right subtitle. The subtitles are in time order, so checking the middle one tells the player whether to look earlier or later.
