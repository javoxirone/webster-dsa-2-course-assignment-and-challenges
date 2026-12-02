r"""
Trace BFS
Run BFS on the example graph (neighbours in alphabetical order).
Write the queue after every dequeue. Then do it again starting from C.

        A
      /   \
     B     C
    / \     \
   D   E --- F
              \
               G

Answer (start A):
dequeue A -> queue [B, C]
dequeue B -> queue [C, D, E]
dequeue C -> queue [D, E, F]
dequeue D -> queue [E, F]
dequeue E -> queue [F]
dequeue F -> queue [G]
dequeue G -> queue []
order: A B C D E F G
levels: {A} {B, C} {D, E, F} {G}

Answer (start C):
dequeue C -> queue [A, F]
dequeue A -> queue [F, B]
dequeue F -> queue [B, E, G]
dequeue B -> queue [E, G, D]
dequeue E -> queue [G, D]
dequeue G -> queue [D]
dequeue D -> queue []
order: C A F B E G D

Key rule: mark a node when it is ENQUEUED, so it never enters twice.

Time: O(V + E), Space: O(V)
"""

from collections import deque

GRAPH = {
    "A": ["B", "C"],
    "B": ["A", "D", "E"],
    "C": ["A", "F"],
    "D": ["B"],
    "E": ["B", "F"],
    "F": ["C", "E", "G"],
    "G": ["F"],
}


def bfs(graph: dict, start: str) -> tuple[list, list]:
    queue = deque([start])
    marked = {start}
    order = []
    trace = []

    while queue:
        u = queue.popleft()
        order.append(u)

        for v in graph[u]:
            if v not in marked:
                marked.add(v)
                queue.append(v)

        trace.append((u, list(queue)))

    return order, trace


def bfs_levels(graph: dict, start: str) -> dict:
    level = {start: 0}
    queue = deque([start])

    while queue:
        u = queue.popleft()

        for v in graph[u]:
            if v not in level:
                level[v] = level[u] + 1
                queue.append(v)

    return level


def shortest_path(graph: dict, start: str, goal: str) -> list:
    prev = {start: None}
    queue = deque([start])

    while queue:
        u = queue.popleft()

        if u == goal:
            break

        for v in graph[u]:
            if v not in prev:
                prev[v] = u
                queue.append(v)

    if goal not in prev:
        return []

    path = []
    while goal is not None:
        path.append(goal)
        goal = prev[goal]

    return path[::-1]


if __name__ == "__main__":
    # Test 1 — lecture walkthrough from A
    order, trace = bfs(GRAPH, "A")

    for u, queue in trace:
        print(f"dequeue {u} -> queue {queue}")

    assert order == ["A", "B", "C", "D", "E", "F", "G"]
    assert [q for _, q in trace] == [
        ["B", "C"],
        ["C", "D", "E"],
        ["D", "E", "F"],
        ["E", "F"],
        ["F"],
        ["G"],
        [],
    ]

    # Test 2 — levels from A
    level = bfs_levels(GRAPH, "A")
    assert level == {"A": 0, "B": 1, "C": 1, "D": 2, "E": 2, "F": 2, "G": 3}

    # Test 3 — practice question 1: start from C
    order, trace = bfs(GRAPH, "C")

    assert order == ["C", "A", "F", "B", "E", "G", "D"]
    assert [q for _, q in trace] == [
        ["A", "F"],
        ["F", "B"],
        ["B", "E", "G"],
        ["E", "G", "D"],
        ["G", "D"],
        ["D"],
        [],
    ]

    # Test 4 — fewest-edge paths
    assert shortest_path(GRAPH, "A", "G") == ["A", "C", "F", "G"]
    assert shortest_path(GRAPH, "D", "G") == ["D", "B", "E", "F", "G"]
    assert shortest_path({"X": [], "Y": []}, "X", "Y") == []

    print("Challenge 1 passed!")
