"""
Activity Selection
Pick the largest set of activities that do not overlap.
Greedy rule: sort by finish time, take an activity if it starts at or
after the finish of the last chosen one.

Answer (11 activities, sorted by finish):
a1 (1, 4)   take, last finish = 4
a2 (3, 5)   skip
a3 (0, 6)   skip
a4 (5, 7)   take, last finish = 7
a5 (3, 9)   skip
a6 (5, 9)   skip
a7 (6, 10)  skip
a8 (8, 11)  take, last finish = 11
a9 (8, 12)  skip
a10 (2, 14) skip
a11 (12, 16) take
result: a1, a4, a8, a11 -> 4 activities

Practice: (1,3) (2,5) (4,6) (6,8) (5,9) -> (1,3), (4,6), (6,8)
Knowledge check: (1,4) (3,5) (4,7) (6,8) -> (1,4), (4,7) -> 2

Earliest start or shortest duration first can fail, earliest finish
is always optimal (exchange argument).

Time: O(n log n), Space: O(n)
"""

from itertools import combinations


def select_activities(acts: list[tuple]) -> list[tuple]:
    acts = sorted(acts, key=lambda a: a[1])
    chosen = []

    for s, f in acts:
        if not chosen or s >= chosen[-1][1]:
            chosen.append((s, f))

    return chosen


def earliest_start(acts: list[tuple]) -> list[tuple]:
    chosen = []

    for s, f in sorted(acts):
        if not chosen or s >= chosen[-1][1]:
            chosen.append((s, f))

    return chosen


def best_by_brute_force(acts: list[tuple]) -> int:
    for r in range(len(acts), 0, -1):
        for subset in combinations(sorted(acts, key=lambda a: a[1]), r):
            if all(subset[i][0] >= subset[i - 1][1] for i in range(1, r)):
                return r

    return 0


if __name__ == "__main__":
    acts = [(1, 4), (3, 5), (0, 6), (5, 7), (3, 9), (5, 9),
            (6, 10), (8, 11), (8, 12), (2, 14), (12, 16)]

    # Test 1 — worked example
    chosen = select_activities(acts)
    print(chosen)

    assert chosen == [(1, 4), (5, 7), (8, 11), (12, 16)]
    assert len(chosen) == best_by_brute_force(acts)

    # Test 2 — practice question
    assert select_activities([(1, 3), (2, 5), (4, 6), (6, 8), (5, 9)]) == [(1, 3), (4, 6), (6, 8)]

    # Test 3 — knowledge check: touching activities are compatible
    assert len(select_activities([(1, 4), (3, 5), (4, 7), (6, 8)])) == 2

    # Test 4 — earliest start fails: X blocks Y and Z
    xyz = [(0, 10), (1, 2), (3, 4)]
    assert len(earliest_start(xyz)) == 1
    assert len(select_activities(xyz)) == 2

    # Test 5 — empty input
    assert select_activities([]) == []

    print("Challenge 5 passed!")
