# Chapter 10 — Greedy Algorithms and Approximation

[Program](main.py) · [Portfolio](../README.md)

## Test Results

I could take Art, Math, and Music back to back from 9 in the morning until noon. In the knapsack test, the laptop and guitar together weighed the same as the stereo and were worth 500 more.

| Strategy | Items | Weight | Total value |
| --- | --- | ---: | ---: |
| Greedy | Stereo | 4 | 3,000 |
| Brute force | Laptop and guitar | 4 | 3,500 |

The program picked four radio stations to reach all eight states. With 5 stations to choose from, there were 32 possible groups to check. With 20 stations, that number grew to 1,048,576.

### Program output

```text
Part 1: Scheduled classes
[('Art', 9.0, 10.0), ('Math', 10.0, 11.0), ('Music', 11.0, 12.0)]
Part 2: Greedy knapsack choice
[('stereo', 3000, 4)]
Part 2: Greedy knapsack value
3000
Part 2: Brute-force knapsack choice
[('laptop', 2000, 3), ('guitar', 1500, 1)]
Part 2: Brute-force knapsack value
3500
Part 2: Gap between brute force and greedy
500
Part 3: Stations chosen, in order
['kone', 'ktwo', 'kthree', 'kfive']
Part 3: Exact solver combinations to check for 5 stations
32
Part 3: Exact solver combinations to check for 20 stations
1048576
Part 3: Exact solver combinations to check for 100 stations
1267650600228229401496703205376
Reflection
In the Huffman tree lab, the greedy step was to merge the two nodes with the lowest frequencies each time. This gives an exactly optimal prefix code because it minimizes the total number of bits needed to encode the symbols.
```

## Reflection Questions

1. **Explain the greedy strategy to someone who has never programmed.**

   I pick the option that looks best at that step. For my schedule, I pick the class that ends first. Then I do the same thing with the 
   classes I still have time for.

2. **Greedy was perfect for scheduling and wrong for the knapsack. What changed about the problem?**

   Every class counts the same, so finishing one early gives me more time to fit other classes. In the knapsack, I have to think about weight and value together. The stereo was worth 3,000 and took up all the space. The laptop and guitar fit together and were worth 3,500.

3. **You already wrote a greedy algorithm in an earlier lab — building the Huffman tree in Chapter 7 repeatedly merges the two lowest-frequency nodes. Is that one exactly optimal, or an approximation?**

   Huffman is exactly optimal. I combine the two nodes with the lowest counts each time. That gives me a prefix code that uses the fewest bits for those counts.
