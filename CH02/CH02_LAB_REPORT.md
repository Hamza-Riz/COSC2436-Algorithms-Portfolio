# Chapter 2 — Selection Sort

[Program](main.py) · [Portfolio](../README.md)

## Test Results

### Finding and sorting numbers

The first three numbers tell me where the smallest value is in each list. In `[5, 3, 6, 2, 10]`, the smallest value is 2. It’s in the fourth spot, which is index 3 because counting starts at 0.

| Test | Input | Result |
| --- | --- | --- |
| Sort five numbers | `[5, 3, 6, 2, 10]` | `[2, 3, 5, 6, 10]` |
| Sort an empty list | `[]` | `[]` |
| Keep repeated values | `[4, 4, 1]` | `[1, 4, 4]` |
| Check the original list after sorting | `[9, 1, 5]` | `[9, 1, 5]` |

### Ranking artists

I ranked the artists from most plays to fewest. Radiohead came first with 156 plays, and Wilco moved from last to third with 111. The Black Keys came last with 35 plays.

### Program output

```text
3
0
0
[2, 3, 5, 6, 10]
[]
[1, 4, 4]
[9, 1, 5]
['Radiohead', 'Kishore Kumar', 'Wilco', 'Neutral Milk Hotel', 'Beck', 'The Strokes', 'The Black Keys']
```

## Reflection Questions

1. **Explain selection sort to someone who has never programmed.**

   I lay my cards face up and pick the lowest one. I put it down first, then look for the lowest card left. I keep doing this until all the cards are in order.

2. **Your list gets twice as long. Does selection sort do twice the work, or more?**

   Doubling the list means more passes and more numbers to check on each early pass. With 5 numbers, I made 10 comparisons in all (4 + 3 + 2 + 1). With 10 numbers, I made 45, over four times as many.

3. **Chapter 2 says arrays are used more often than linked lists in practice. Based on what you built, why would that be?**

   My code keeps track of the position of the smallest number. With an array, I can go straight to that position. With a linked list, I have to follow the links one at a time to get there.
