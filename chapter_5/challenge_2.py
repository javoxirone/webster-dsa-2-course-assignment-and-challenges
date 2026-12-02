"""
Trace DFS
Run DFS with a stack on the example graph. Push unvisited neighbours
in reverse order so the alphabetically first one ends up on top.
Then run it from G. Where does a skipped duplicate appear?

Answer (start A), stack written top first:
pop A -> [B, C]
pop B -> [D, E, C]
pop D -> [E, C]
pop E -> [F, C]
pop F -> [C, G, C]
pop C -> [G, C]
pop G -> [C]
pop C -> skip, already visited
order: A B D E F C G

Answer (start G):
pop G -> [F]
pop F -> [C, E]
pop C -> [A, E]
pop A -> [B, E]
pop B -> [D, E, E]
pop D -> [E, E]
pop E -> [E]
pop E -> skip, already visited
order: G F C A B D E
E was pushed twice (by F and by B), the second copy is skipped at the end.

Key rule: mark a node when it is POPPED.

Time: O(V + E), Space: O(V + E) for the stack
"""

GRAPH = {
    "A": ["B", "C"],
    "B": ["A", "D", "E"],
    "C": ["A", "F"],
    "D": ["B"],
    "E": ["B", "F"],
    "F": ["C", "E", "G"],
    "G": ["F"],
}


def dfs(graph: dict, start: str) -> tuple[list, list, list]:
    stack = [start]
    visited = set()
    order = []
    trace = []
    skipped = []

    while stack:
        u = stack.pop()

        if u in visited:
            skipped.append(u)
            continue

        visited.add(u)
        order.append(u)

        for v in reversed(graph[u]):
            if v not in visited:
                stack.append(v)

        trace.append((u, stack[::-1]))  # top first

    return order, trace, skipped


def dfs_recursive(graph: dict, u: str, visited=None) -> list:
    if visited is None:
        visited = []

    visited.append(u)

    for v in graph[u]:
        if v not in visited:
            dfs_recursive(graph, v, visited)

    return visited


if __name__ == "__main__":
    # Test 1 — lecture walkthrough from A
    order, trace, skipped = dfs(GRAPH, "A")

    for u, stack in trace:
        print(f"pop {u} -> stack {stack}")

    assert order == ["A", "B", "D", "E", "F", "C", "G"]
    assert [s for _, s in trace] == [
        ["B", "C"],
        ["D", "E", "C"],
        ["E", "C"],
        ["F", "C"],
        ["C", "G", "C"],
        ["G", "C"],
        ["C"],
    ]
    assert skipped == ["C"]

    # Test 2 — practice question 2: start from G
    order, trace, skipped = dfs(GRAPH, "G")

    assert order == ["G", "F", "C", "A", "B", "D", "E"]
    assert trace[4] == ("B", ["D", "E", "E"])
    assert skipped == ["E"]

    # Test 3 — recursive version gives the same order
    assert dfs_recursive(GRAPH, "A") == ["A", "B", "D", "E", "F", "C", "G"]
    assert dfs_recursive(GRAPH, "G") == ["G", "F", "C", "A", "B", "D", "E"]

    # Test 4 — BFS and DFS visit the same nodes in a different order
    assert sorted(order) == sorted(GRAPH)

    print("Challenge 2 passed!")
