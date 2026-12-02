"""
Floyd-Warshall
All-pairs shortest paths. Allow one more middle vertex (pivot) k at a time:
D[i][j] = min(D[i][j], D[i][k] + D[k][j])

Graph: A->B 4, A->D 5, B->C 1, B->E 6, C->A 2,
       C->D 3, D->C 1, D->E 2, E->A 1, E->D 4

Answer:
pivot A: C->B = 6, E->B = 5
pivot B: A->C = 5, A->E = 10, C->E = 12, E->C = 6
pivot C: B->A = 3, B->D = 4, D->A = 3, D->B = 7
pivot D: A->E = 7, C->E = 5, E->C = 5
pivot E: nothing changes

Final D (row = from, column = to):
     A  B  C  D  E
A    0  4  5  5  7
B    3  0  1  4  6
C    2  6  0  3  5
D    3  7  1  0  2
E    1  5  5  4  0

A -> E = 7 through D (P[A][E] = D): A -> D -> E.
B -> A = 3 through C: B -> C -> A.
A negative number on the diagonal means a negative cycle.

Time: O(n^3), Space: O(n^2)
"""

INF = float("inf")


def floyd_warshall(names: list, edges: list) -> tuple[list, list]:
    n = len(names)
    idx = {name: i for i, name in enumerate(names)}

    D = [[INF] * n for _ in range(n)]
    P = [[None] * n for _ in range(n)]   # last pivot that improved i -> j

    for i in range(n):
        D[i][i] = 0

    for u, v, w in edges:
        D[idx[u]][idx[v]] = w

    for k in range(n):
        for i in range(n):
            for j in range(n):
                if D[i][k] + D[k][j] < D[i][j]:
                    D[i][j] = D[i][k] + D[k][j]
                    P[i][j] = k

    if any(D[i][i] < 0 for i in range(n)):
        raise ValueError("negative cycle detected")

    return D, P


def rebuild(names: list, P: list, i: int, j: int) -> list:
    k = P[i][j]

    if k is None:
        return [names[i], names[j]]

    return rebuild(names, P, i, k) + rebuild(names, P, k, j)[1:]


NAMES = ["A", "B", "C", "D", "E"]
EDGES = [
    ("A", "B", 4),
    ("A", "D", 5),
    ("B", "C", 1),
    ("B", "E", 6),
    ("C", "A", 2),
    ("C", "D", 3),
    ("D", "C", 1),
    ("D", "E", 2),
    ("E", "A", 1),
    ("E", "D", 4),
]


if __name__ == "__main__":
    D, P = floyd_warshall(NAMES, EDGES)

    print("    " + "  ".join(NAMES))
    for name, row in zip(NAMES, D):
        print(name, " ", "  ".join(str(x) for x in row))

    # Test 1 — final matrix from the lecture
    assert D == [
        [0, 4, 5, 5, 7],
        [3, 0, 1, 4, 6],
        [2, 6, 0, 3, 5],
        [3, 7, 1, 0, 2],
        [1, 5, 5, 4, 0],
    ]

    # Test 2 — rebuild paths from P
    A, B, C, D_, E = range(5)

    assert NAMES[P[A][E]] == "D"
    assert rebuild(NAMES, P, A, E) == ["A", "D", "E"]
    assert NAMES[P[B][A]] == "C"
    assert rebuild(NAMES, P, B, A) == ["B", "C", "A"]
    assert rebuild(NAMES, P, D_, B) == ["D", "C", "A", "B"]
    assert rebuild(NAMES, P, A, B) == ["A", "B"]

    # Test 3 — negative edges are fine without a negative cycle
    D2, _ = floyd_warshall(["X", "Y", "Z"], [("X", "Y", 4), ("Y", "Z", -2), ("X", "Z", 3)])
    assert D2[0][2] == 2

    # Test 4 — negative cycle shows up on the diagonal
    try:
        floyd_warshall(["P", "Q", "R"], [("P", "Q", 1), ("Q", "R", -3), ("R", "P", 1)])
        assert False
    except ValueError:
        pass

    print("Challenge 3 passed!")
