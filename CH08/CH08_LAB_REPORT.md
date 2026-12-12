# Chapter 8 — Balanced Trees

[Program](main.py) · [Portfolio](../README.md)

## Test Results

I put the same 12 numbers into both trees. Finding 80 took 3 comparisons in Tree A and 12 in Tree B.

| Insertion order | Tree | Height | Comparisons to find 80 |
| --- | --- | ---: | ---: |
| Mixed | Ordinary BST (A) | 4 | 3 |
| Sorted | Ordinary BST (B) | 12 | 12 |

I added the same numbers in sorted order to the AVL tree. It used rotations to stay balanced and ended up with a height of 4.

### Program output

```text
=== PART 1: Basic BST operations ===
[20, 30, 40, 50, 70]
3
True
3
=== PART 2: Same values, different insertion order ===
Tree A height: 4
Tree B height: 12
Tree A in-order: [10, 20, 25, 30, 35, 40, 45, 50, 60, 65, 70, 80]
Tree B in-order: [10, 20, 25, 30, 35, 40, 45, 50, 60, 65, 70, 80]
Tree A search comparisons for largest value: 3
Tree B search comparisons for largest value: 12
=== PART 3: AVL rotations fix the shape ===
AVL tree height after sorted insertion: 4
=== REFLECTION ===
See comments above for the reflection table.
```

## Reflection Questions

1. **Explain a binary search tree to someone who has never programmed.**

   A binary search tree is like a game where you guess a number and get told to go higher or lower. Each node is a spot that holds a number. Smaller numbers go to the left, and bigger numbers go to the right. You keep choosing a side until you find the number or reach an empty spot.

2. **A tree built from sorted input performs no better than a plain list. Explain why, using your own two trees.**

   In Tree A, I added the numbers in a mixed order. Its height was 4, and finding the biggest number took 3 comparisons. In Tree B, I added the numbers in sorted order. Every number went to the right, so the tree became one long chain. Its height was 12, and finding the biggest number took 12 comparisons. It was like going through a linked list because I had to check every number.

3. **Chapter 8 says balanced trees are used for database indexes. Based on what you built, why is a tree a good fit for that job?**

   A balanced tree helps a database find information without checking every record. In my code, the sorted BST had a height of 12, but the AVL tree had a height of 4 with the same numbers. The rotations kept the tree balanced, so there were fewer levels to search through. This makes a balanced tree useful when a database has a lot of records.
