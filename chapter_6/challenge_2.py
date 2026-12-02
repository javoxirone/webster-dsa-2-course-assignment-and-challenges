"""
Bellman-Ford Round by Round
Read only the OLD values (round k - 1) and write the NEW ones (round k).
Then d(k)[v] = cheapest path to v that uses at most k edges.

d(k)[b] = min( d(k-1)[b], min over edges (a, b) of d(k-1)[a] + w(a, b) )

Answer (same graph as challenge 1, source A):
round  A  B   C   D    E    F    G
0      0  inf inf inf  inf  inf  inf
1      0  2   inf 5    inf  3    inf
2      0  -1  inf 5    3    3    inf
3      0  -1  0   5    0    3    6
4      0  -1  -3  5    0    3    3
5      0  -1  -3  2    0    3    1
6      0  -1  -3  0    0    3    1

Slower than the in-place version (6 rounds instead of 2), but each
row has a clear meaning. Same final answer.

Negative cycle: after n - 1 rounds, if any edge still relaxes the
distances can keep dropping forever, so there is no shortest path.
S -> A 2, A -> B 2, B -> S -5 (lap cost -1) is reported.

Time: O(V * E), Space: O(V)
"""

INF = float("inf")


def bellman_ford_rounds(vertices: list, edges: list, source) -> list[dict]:
    dist = {v: INF for v in vertices}
    dist[source] = 0
    history = [dist.copy()]

    for _ in range(1, len(vertices)):
        new = dist.copy()

        for a, b, w in edges:
            if dist[a] + w < new[b]:
                new[b] = dist[a] + w

        dist = new
        history.append(dist.copy())

    for a, b, w in edges:
        if dist[a] + w < dist[b]:
            raise ValueError("negative cycle reachable from source")

    return history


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
    history = bellman_ford_rounds(VERTICES, EDGES, "A")

    for k, row in enumerate(history):
        print(k, [row[v] for v in VERTICES])

    # Test 1 — every round from the table above
    expected = [
        [0, INF, INF, INF, INF, INF, INF],
        [0, 2, INF, 5, INF, 3, INF],
        [0, -1, INF, 5, 3, 3, INF],
        [0, -1, 0, 5, 0, 3, 6],
        [0, -1, -3, 5, 0, 3, 3],
        [0, -1, -3, 2, 0, 3, 1],
        [0, -1, -3, 0, 0, 3, 1],
    ]
    assert [[row[v] for v in VERTICES] for row in history] == expected

    # Test 2 — round 1 only knows the direct edges from A
    assert history[1]["F"] == 3 and history[1]["C"] == INF

    # Test 3 — distances never go up from one round to the next
    for k in range(1, len(history)):
        assert all(history[k][v] <= history[k - 1][v] for v in VERTICES)

    # Test 4 — negative cycle demo from the lecture
    try:
        bellman_ford_rounds(["S", "A", "B"], [("S", "A", 2), ("A", "B", 2), ("B", "S", -5)], "S")
        assert False
    except ValueError as e:
        assert "negative cycle" in str(e)

    print("Challenge 2 passed!")
