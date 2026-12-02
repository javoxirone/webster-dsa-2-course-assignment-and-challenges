"""
Dijkstra's Algorithm
Cheapest paths from A in the weighted (undirected) example graph:
A-B 4, A-C 2, B-C 1, B-D 5, C-D 8, C-E 10, D-E 2, D-F 6, E-F 3

Answer:
settle  A  B  C  D   E   F
A       0  4  2  inf inf inf
C       0  3  2  10  12  inf
B       0  3  2  8   12  inf
D       0  3  2  8   10  14
E       0  3  2  8   10  13
F       0  3  2  8   10  13

A -> F costs 13: A -> C -> B -> D -> E -> F

Practice: change C-E to weight 3 and redo the table.
settle  A  B  C  D   E   F
A       0  4  2  inf inf inf
C       0  3  2  10  5   inf
B       0  3  2  8   5   inf
E       0  3  2  7   5   8
D       0  3  2  7   5   8
F       0  3  2  7   5   8

Yes, the path to F changes: A -> C -> E -> F, cost 8.
D also gets cheaper (7 via A -> C -> E -> D).

Time: O((V + E) log V), Space: O(V)
"""

import heapq

INF = float("inf")


def build_graph(edges: list[tuple]) -> dict:
    graph = {}

    for u, v, w in edges:
        graph.setdefault(u, []).append((v, w))
        graph.setdefault(v, []).append((u, w))

    return graph


def dijkstra(graph: dict, src: str) -> tuple[dict, dict, list]:
    dist = {v: INF for v in graph}
    prev = {v: None for v in graph}
    dist[src] = 0

    heap = [(0, src)]
    settled = []

    while heap:
        d, u = heapq.heappop(heap)

        if u in settled:
            continue

        settled.append(u)

        for v, w in graph[u]:
            if v not in settled and d + w < dist[v]:
                dist[v] = d + w
                prev[v] = u
                heapq.heappush(heap, (dist[v], v))

    return dist, prev, settled


def path_to(prev: dict, target: str) -> list:
    path = []

    while target is not None:
        path.append(target)
        target = prev[target]

    return path[::-1]


EDGES = [
    ("A", "B", 4),
    ("A", "C", 2),
    ("B", "C", 1),
    ("B", "D", 5),
    ("C", "D", 8),
    ("C", "E", 10),
    ("D", "E", 2),
    ("D", "F", 6),
    ("E", "F", 3),
]


if __name__ == "__main__":
    # Test 1 — lecture walkthrough
    dist, prev, settled = dijkstra(build_graph(EDGES), "A")

    for v in sorted(dist):
        print(v, dist[v], " -> ".join(path_to(prev, v)))

    assert settled == ["A", "C", "B", "D", "E", "F"]
    assert dist == {"A": 0, "B": 3, "C": 2, "D": 8, "E": 10, "F": 13}
    assert path_to(prev, "B") == ["A", "C", "B"]
    assert path_to(prev, "F") == ["A", "C", "B", "D", "E", "F"]

    # Test 2 — practice question 3: C-E becomes 3
    changed = [(u, v, 3 if (u, v) == ("C", "E") else w) for u, v, w in EDGES]
    dist, prev, settled = dijkstra(build_graph(changed), "A")

    assert settled == ["A", "C", "B", "E", "D", "F"]
    assert dist == {"A": 0, "B": 3, "C": 2, "D": 7, "E": 5, "F": 8}
    assert path_to(prev, "F") == ["A", "C", "E", "F"]
    assert path_to(prev, "D") == ["A", "C", "E", "D"]

    # Test 3 — unreachable node stays at infinity
    graph = build_graph([("X", "Y", 1)])
    graph["Z"] = []
    dist, _, _ = dijkstra(graph, "X")

    assert dist == {"X": 0, "Y": 1, "Z": INF}

    print("Challenge 3 passed!")
