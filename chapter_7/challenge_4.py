"""
Scheduling with Deadlines and Profit
Every job takes one time unit and has a deadline and a profit.
A job earns its profit only if it finishes by its deadline.
Greedy: take jobs by profit (largest first) and keep a job if the
chosen set, sorted by deadline, still meets every deadline.

Answer (5 jobs, id: deadline, profit):
1: (1, 20)  2: (3, 38)  3: (2, 16)  4: (1, 10)  5: (1, 30)

sorted by profit: 2, 5, 1, 3, 4
S = {2}           feasible -> 2
S = {2, 5}        feasible -> 5, 2
S = {2, 5, 1}     no (1 and 5 both need slot 1)
S = {2, 5, 3}     feasible -> 5, 3, 2
S = {2, 5, 3, 4}  no
best schedule 5, 3, 2 -> 30 + 16 + 38 = 84

4-job example {1: (2, 30), 2: (1, 25), 3: (1, 40), 4: (2, 35)}
greedy -> [3, 4], 75 (same as brute force)

Time: O(n^2) greedy, about n! brute force, Space: O(n)
"""

from itertools import permutations


def feasible(seq: list, jobs: dict) -> bool:
    return all(pos <= jobs[j][0] for pos, j in enumerate(seq, 1))


def greedy(jobs: dict) -> tuple[list, int]:
    S = []

    for j in sorted(jobs, key=lambda j: -jobs[j][1]):
        K = sorted(S + [j], key=lambda x: jobs[x][0])
        if feasible(K, jobs):
            S = K

    return S, sum(jobs[j][1] for j in S)


def brute_force(jobs: dict) -> tuple[list, int]:
    best, best_profit = [], 0

    for r in range(1, len(jobs) + 1):
        for order in permutations(jobs, r):
            if feasible(order, jobs):
                p = sum(jobs[j][1] for j in order)
                if p > best_profit:
                    best, best_profit = list(order), p

    return best, best_profit


if __name__ == "__main__":
    small = {1: (2, 30), 2: (1, 25), 3: (1, 40), 4: (2, 35)}
    five = {1: (1, 20), 2: (3, 38), 3: (2, 16), 4: (1, 10), 5: (1, 30)}

    # Test 1 — 4-job example
    assert greedy(small) == ([3, 4], 75)
    assert brute_force(small) == ([3, 4], 75)

    # Test 2 — 5-job worked example
    assert greedy(five) == ([5, 3, 2], 84)
    assert brute_force(five)[1] == 84

    # Test 3 — feasibility checks from the table
    assert feasible([5, 2], five)
    assert not feasible([5, 1, 2], five)
    assert feasible([5, 3, 2], five)

    # Test 4 — every job fits
    easy = {1: (3, 10), 2: (3, 20), 3: (3, 30)}
    assert greedy(easy)[1] == 60

    print("Challenge 4 passed!")
