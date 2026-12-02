"""
Kruskal's Algorithm
Minimum spanning tree: sort the edges by weight, take an edge if it
joins two different components (union-find), stop at V - 1 edges.

Answer (6 vertices, 7 edges):
B-C 1  take
D-E 2  take
A-B 3  take
C-D 4  take
B-D 5  skip, B and D are already connected (cycle)
E-F 6  take
A-C 7  skip (cycle)
MST: 5 edges, total 1 + 2 + 3 + 4 + 6 = 16

Practice: A-B 2, B-C 3, A-C 4, C-D 1 -> C-D, A-B, B-C, total 6 (A-C skipped)
Knowledge check: B-C 1, D-E 2, A-B 3, C-D 4, B-D 5 -> B-D is skipped

Time: O(E log E), Space: O(V)
"""


class UnionFind:
    def __init__(self, vertices):
        self.parent = {v: v for v in vertices}

    def find(self, x):
        while self.parent[x] != x:
            self.parent[x] = self.parent[self.parent[x]]  # path compression
            x = self.parent[x]
        return x

    def union(self, a, b) -> bool:
        ra, rb = self.find(a), self.find(b)

        if ra == rb:
            return False

        self.parent[ra] = rb
        return True


def kruskal(vertices, edges: list[tuple]) -> tuple[list, int, list]:
    uf = UnionFind(vertices)
    mst, skipped, total = [], [], 0

    for w, u, v in sorted(edges):
        if uf.union(u, v):
            mst.append((u, v, w))
            total += w
        else:
            skipped.append((u, v, w))

    return mst, total, skipped


if __name__ == "__main__":
    # Test 1 — worked example
    edges = [(1, "B", "C"), (2, "D", "E"), (3, "A", "B"), (4, "C", "D"),
             (5, "B", "D"), (6, "E", "F"), (7, "A", "C")]
    mst, total, skipped = kruskal("ABCDEF", edges)

    print(mst)
    print("total weight", total)

    assert mst == [("B", "C", 1), ("D", "E", 2), ("A", "B", 3), ("C", "D", 4), ("E", "F", 6)]
    assert total == 16
    assert skipped == [("B", "D", 5), ("A", "C", 7)]
    assert len(mst) == 6 - 1

    # Test 2 — practice question
    mst, total, skipped = kruskal("ABCD", [(2, "A", "B"), (3, "B", "C"), (4, "A", "C"), (1, "C", "D")])

    assert [(u, v) for u, v, _ in mst] == [("C", "D"), ("A", "B"), ("B", "C")]
    assert total == 6
    assert skipped == [("A", "C", 4)]

    # Test 3 — knowledge check 10
    _, _, skipped = kruskal("ABCDE", [(1, "B", "C"), (2, "D", "E"), (3, "A", "B"), (4, "C", "D"), (5, "B", "D")])
    assert skipped == [("B", "D", 5)]

    # Test 4 — disconnected graph gives a spanning forest
    mst, total, _ = kruskal("ABCD", [(1, "A", "B"), (2, "C", "D")])
    assert len(mst) == 2 and total == 3

    print("Challenge 6 passed!")
