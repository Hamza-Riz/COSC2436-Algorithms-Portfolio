"""
Lab: "Cheapest Route" -- Weighted Graphs and Dijkstra's Algorithm

Part 1: Implement Dijkstra's algorithm (dict-of-dicts weighted graph).
Part 2: Compare BFS "fewest hops" vs Dijkstra "lowest cost" on a small
        San Francisco style map (Twin Peaks -> Golden Gate Bridge).
Part 3: Break Dijkstra's algorithm on purpose with a negative-weight edge.

All graphs below are hardcoded literals -- no randomness, no file I/O --
so the autograder can check exact costs, parents, and paths.
"""

from collections import deque

INFINITY = float("inf")


# ---------------------------------------------------------------------------
# PART 1: Weighted graphs and Dijkstra's algorithm
# ---------------------------------------------------------------------------

def find_lowest_cost_node(costs, processed):
    """Return the cheapest unprocessed node with a finite cost."""
    lowest_cost = INFINITY
    lowest_cost_node = None

    for node, cost in costs.items():
        if node not in processed and cost < lowest_cost:
            lowest_cost = cost
            lowest_cost_node = node

    return lowest_cost_node


def dijkstra(graph, start, finish):
    """Return the costs and parents tables using the lab's initialization."""
    costs = {}
    parents = {}

    for node in graph:
        costs[node] = INFINITY
        parents[node] = None

    for neighbor, weight in graph[start].items():
        costs[neighbor] = weight
        parents[neighbor] = start

    # The processed list keeps us from picking the same node again.
    # Without it, the cheapest node could keep getting selected forever,
    # so we would repeat its edge checks and never finish the algorithm.
    processed = []
    node = find_lowest_cost_node(costs, processed)

    while node is not None:
        cost = costs[node]
        neighbors = graph[node]

        for neighbor, weight in neighbors.items():
            new_cost = cost + weight
            if new_cost < costs[neighbor]:
                costs[neighbor] = new_cost
                parents[neighbor] = node

        processed.append(node)
        node = find_lowest_cost_node(costs, processed)

    return costs, parents


def build_path(parents, start, finish):
    """Follow parents backward, then reverse the path."""
    path = []
    node = finish

    while node is not None:
        path.append(node)
        node = parents.get(node)

    path.reverse()
    return path


# Book's warm-up graph: Start / A / B / Finish (dict-of-dicts)
book_graph = {}
book_graph["start"] = {"a": 6, "b": 2}
book_graph["a"] = {"finish": 1}
book_graph["b"] = {"a": 3, "finish": 5}
book_graph["finish"] = {}


# ---------------------------------------------------------------------------
# PART 2: Fewest hops vs. lowest cost (Twin Peaks -> Golden Gate Bridge)
# ---------------------------------------------------------------------------

def bfs_shortest_path(graph, start, finish):
    """ Provided from Chapter 6: breadth-first search finds the path with the
    FEWEST EDGES (hops) on an unweighted graph (dict-of-lists). This
    function is already implemented for you -- study it, don't edit it.
    """
    queue = deque([start])
    visited = set([start])
    parents = {start: None}

    while queue:
        node = queue.popleft()
        if node == finish:
            break
        for neighbor in graph.get(node, []):
            if neighbor not in visited:
                visited.add(neighbor)
                parents[neighbor] = node
                queue.append(neighbor)

    path = []
    node = finish
    while node is not None:
        path.append(node)
        node = parents.get(node)
    path.reverse()
    return path


sf_unweighted = {
    "twin_peaks": ["a", "c"],
    "a": ["b"],
    "b": ["golden_gate"],
    "c": ["d"],
    "d": ["e"],
    "e": ["golden_gate"],
    "golden_gate": [],
}

sf_weighted = {
    "twin_peaks": {"a": 10, "c": 3},
    "a": {"b": 10},
    "b": {"golden_gate": 10},
    "c": {"d": 3},
    "d": {"e": 3},
    "e": {"golden_gate": 3},
    "golden_gate": {},
}


# ---------------------------------------------------------------------------
# PART 3: Break Dijkstra's algorithm on purpose (negative-weight edge)
# ---------------------------------------------------------------------------

negative_graph = {
    "start": {"b": 1, "a": 2},
    "a": {"b": -10, "finish": 100},
    "b": {"finish": 5},
    "finish": {},
}


def main():
    print("=== Part 1: Book's Start/A/B/Finish graph ===")
    costs, parents = dijkstra(book_graph, "start", "finish")
    print(costs)
    print(parents)
    path = build_path(parents, "start", "finish")
    print(path)

    print("=== Part 2: Twin Peaks -> Golden Gate Bridge ===")
    bfs_path = bfs_shortest_path(sf_unweighted, "twin_peaks", "golden_gate")
    print("BFS path (fewest hops):")
    print(bfs_path)

    sf_costs, sf_parents = dijkstra(sf_weighted, "twin_peaks", "golden_gate")
    dijkstra_path = build_path(sf_parents, "twin_peaks", "golden_gate")
    print("Dijkstra path (lowest cost):")
    print(dijkstra_path)
    print("Dijkstra total cost:")
    print(sf_costs.get("golden_gate"))

    # BFS calls the path with the fewest edges the shortest: it chooses
    # twin_peaks -> a -> b -> golden_gate, with 3 hops and cost 30.
    # Dijkstra adds the weights instead: it chooses
    # twin_peaks -> c -> d -> e -> golden_gate, with 4 hops and cost 12.

    print("=== Part 3: Negative-weight edge breaks Dijkstra ===")
    neg_costs, neg_parents = dijkstra(negative_graph, "start", "finish")
    print(neg_costs)
    print(neg_parents)
    neg_path = build_path(neg_parents, "start", "finish")
    print(neg_path)

    # Node b is processed too early at cost 1 and sets finish to 6;
    # processing a at cost 2 later lowers b to -8, but b is not processed
    # again, so finish incorrectly stays at 6 instead of -3.
    # Dijkstra assumes a processed node cannot get a cheaper route later,
    # but the negative edge breaks that assumption.
    # Bellman-Ford handles negative edges and detects reachable negative cycles.

    # The updated parents still give start -> a -> b -> finish, whose
    # actual cost is -3; the reported finish cost of 6 is inconsistent
    # because b's improved cost was never passed on to finish.

    # Reflection: Real routing software gets edge costs from things like
    # travel-time estimates, toll prices, elevation, or measured network
    # latency. Changing the weights changes which route has the lowest
    # total: minimizing tolls can choose a different route than minimizing
    # travel time, even though the algorithm's code stays the same.


if __name__ == "__main__":
    main()

