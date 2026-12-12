# Chapter 9 — Dijkstra's Algorithm

[Program](main.py) · [Portfolio](../README.md)

## Test Results

### Tracing the cheapest path

Going straight to `a` cost 6, but going through `b` cost 5. The last step added 1, so `start → b → a → finish` cost 6 in total. The table shows `inf` for `start` because the code fills in the costs of its neighbors first and leaves `start` unchanged.

### Twin Peaks to the Golden Gate Bridge

| Search | Route | Hops | Total cost |
| --- | --- | ---: | ---: |
| BFS | `twin_peaks → a → b → golden_gate` | 3 | 30 |
| Dijkstra | `twin_peaks → c → d → e → golden_gate` | 4 | 12 |

BFS picked the route with fewer steps. Dijkstra’s algorithm added up the costs and saved 18 cost units by taking one extra step.

### What went wrong with the negative edge?

The program printed **6** because it cost 1 to reach `b` and 5 more to finish. The negative edge later lowered the cost of reaching `b` to −8. The program had already checked `b`, so it missed the new total of **−3** (−8 + 5).

### Program output

```text
=== Part 1: Book's Start/A/B/Finish graph ===
{'start': inf, 'a': 5, 'b': 2, 'finish': 6}
{'start': None, 'a': 'b', 'b': 'start', 'finish': 'a'}
['start', 'b', 'a', 'finish']
=== Part 2: Twin Peaks -> Golden Gate Bridge ===
BFS path (fewest hops):
['twin_peaks', 'a', 'b', 'golden_gate']
Dijkstra path (lowest cost):
['twin_peaks', 'c', 'd', 'e', 'golden_gate']
Dijkstra total cost:
12
=== Part 3: Negative-weight edge breaks Dijkstra ===
{'start': inf, 'a': 2, 'b': -8, 'finish': 6}
{'start': None, 'a': 'start', 'b': 'a', 'finish': 'b'}
['start', 'a', 'b', 'finish']
```

## Reflection Questions

1. **Explain Dijkstra's algorithm to someone who has never programmed.**

   When I plan a drive, I write down the fastest time I know for each stop. I check the closest stop I haven’t visited yet. If taking a road from there saves time, I update my notes and mark the new route.

2. **Why does the algorithm always pick the cheapest unprocessed node next, instead of going in order?**

   I can check the cheapest stop first because each new road adds zero or more to the cost. Going through a more expensive stop can’t make that trip cheaper. In my lab, checking `b` first brought the cost of reaching `a` down from 6 to 5.

3. **Where does the "cost" on an edge come from in real routing software, and how does changing what you measure change the answer without changing the algorithm?**

   Real routing software gets edge costs from things like travel-time estimates, toll prices, elevation, or measured network latency. Changing the weights changes which route has the lowest total: minimizing tolls can choose a different route than minimizing travel time, even though the algorithm's code stays the same.
