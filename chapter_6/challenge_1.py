"""
Bellman-Ford Step by Step
Shortest paths from A. Relax all 11 edges in this fixed order every pass:
A->F 3, A->B 2, A->D 5, B->E 1, D->E 1, E->C -3,
E->G 3, C->B 7, C->G 4, G->D -1, F->B -4

Answer:
pass 1: F=3, B=2, D=5, E=3, C=0, G=6, G=4, D=3, B=-1   (9 updates)
pass 2: E=0, C=-3, G=3, G=1, D=0                     (5 updates)
pass 3: no change -> converged, no negative cycle

node  cost  path
B     -1    A -> F -> B
C     -3    A -> F -> B -> E -> C
D      0    A -> F -> B -> E -> C -> G -> D
E      0    A -> F -> B -> E
F      3    A -> F
G      1    A -> F -> B -> E -> C -> G

Only 2 passes changed something. The worst case is V - 1 = 6 passes.

Time: O(V * E), Space: O(V)
"""

INF = float("inf")


def bellman_ford(vertices: list, edges: list, source) -> tuple[dict, dict, list]:
    dist = {v: INF for v in vertices}
    prev = {v: None for v in vertices}
    dist[source] = 0

    updates_per_pass = []

    for _ in range(len(vertices) - 1):
        updates = 0

        for u, v, w in edges:
            if dist[u] + w < dist[v]:
                dist[v] = dist[u] + w
                prev[v] = u
                updates += 1

        updates_per_pass.append(updates)

        if updates == 0:
            break

    for u, v, w in edges:
        if dist[u] + w < dist[v]:
            raise ValueError("negative cycle reachable from source")

    return dist, prev, updates_per_pass


def path_to(prev: dict, target) -> list:
    path = []

    while target is not None:
        path.append(target)
        target = prev[target]

    return path[::-1]


VERTICES = ["A", "B", "C", "D", "E", "F", "G"]
EDGES = [
    ("A", "F", 3),
    ("A", "B", 2),
    ("A", "D", 5),
    ("B", "E", 1),
    ("D", "E", 1),
    ("E", "C", -3),
    ("E", "G", 3),
    ("C", "B", 7),
    ("C", "G", 4),
    ("G", "D", -1),
    ("F", "B", -4),
]


if __name__ == "__main__":
    # Test 1 — lecture example
    dist, prev, passes = bellman_ford(VERTICES, EDGES, "A")

    for v in VERTICES[1:]:
        print(v, dist[v], " -> ".join(path_to(prev, v)))

    assert passes == [9, 5, 0]
    assert dist == {"A": 0, "B": -1, "C": -3, "D": 0, "E": 0, "F": 3, "G": 1}

    # Test 2 — rebuild paths with prev
    assert path_to(prev, "B") == ["A", "F", "B"]
    assert path_to(prev, "C") == ["A", "F", "B", "E", "C"]
    assert path_to(prev, "D") == ["A", "F", "B", "E", "C", "G", "D"]
    assert path_to(prev, "G") == ["A", "F", "B", "E", "C", "G"]

    # Test 3 — negative cycle P -> Q -> R -> P costs 1 - 3 + 1 = -1
    try:
        bellman_ford(["P", "Q", "R"], [("P", "Q", 1), ("Q", "R", -3), ("R", "P", 1)], "P")
        assert False
    except ValueError:
        pass

    # Test 4 — unreachable vertex stays at infinity
    dist, _, _ = bellman_ford(["S", "T", "U"], [("S", "T", 5)], "S")
    assert dist == {"S": 0, "T": 5, "U": INF}

    print("Challenge 1 passed!")
