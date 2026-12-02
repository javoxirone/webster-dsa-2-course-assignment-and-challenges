"""
Scheduling: Shortest Job First and Earliest Deadline First
1. Jobs of 5, 8 and 3 minutes on one server. Find the order with the
   smallest total time in the system (waiting + processing).
2. Minimize the maximum lateness with deadlines.

Answer:
order      total time
1, 2, 3    5 + 13 + 16 = 34
1, 3, 2    5 + 8 + 16  = 29
2, 1, 3    8 + 13 + 16 = 37
2, 3, 1    8 + 11 + 16 = 35
3, 1, 2    3 + 8 + 16  = 27   <- best, shortest first
3, 2, 1    3 + 11 + 16 = 30

Practice: jobs 4, 1, 3 -> order 1, 3, 4 -> waits 0, 1, 4 -> avg 1.67
Knowledge check: jobs 6, 2, 4 -> order 2, 4, 6 -> waits 0, 2, 6 -> avg 2.67

Earliest deadline first, (time, due):
J1 (3, 6)  J2 (2, 8)  J3 (1, 9)  J4 (4, 9)  J5 (3, 14)  J6 (2, 15)
done: 3, 5, 6, 10, 13, 15 -> only J4 is late (10 - 9 = 1)
max lateness = 1

Time: O(n log n) greedy, O(n * n!) brute force, Space: O(n)
"""

from itertools import permutations


def total_time(order: list, times: dict) -> int:
    t = total = 0

    for j in order:
        t += times[j]
        total += t

    return total


def brute_force(times: dict) -> tuple:
    best = min(permutations(times), key=lambda o: total_time(o, times))
    return list(best), total_time(best, times)


def shortest_first(times: dict) -> tuple:
    order = sorted(times, key=times.get)
    return order, total_time(order, times)


def average_wait(durations: list[int]) -> float:
    t = waited = 0

    for d in sorted(durations):
        waited += t
        t += d

    return waited / len(durations)


def earliest_deadline_first(jobs: dict) -> tuple[list, int]:
    order = sorted(jobs, key=lambda j: jobs[j][1])
    t = max_late = 0

    for j in order:
        t += jobs[j][0]
        max_late = max(max_late, t - jobs[j][1])

    return order, max_late


if __name__ == "__main__":
    times = {1: 5, 2: 8, 3: 3}

    # Test 1 — every order, from the table
    totals = {o: total_time(o, times) for o in permutations(times)}
    assert totals == {
        (1, 2, 3): 34,
        (1, 3, 2): 29,
        (2, 1, 3): 37,
        (2, 3, 1): 35,
        (3, 1, 2): 27,
        (3, 2, 1): 30,
    }

    # Test 2 — greedy matches brute force
    assert shortest_first(times) == ([3, 1, 2], 27)
    assert brute_force(times) == ([3, 1, 2], 27)

    # Test 3 — average waiting time
    assert round(average_wait([4, 1, 3]), 2) == 1.67
    assert round(average_wait([6, 2, 4]), 2) == 2.67

    # Test 4 — earliest deadline first
    jobs = {
        "J1": (3, 6),
        "J2": (2, 8),
        "J3": (1, 9),
        "J4": (4, 9),
        "J5": (3, 14),
        "J6": (2, 15),
    }
    order, late = earliest_deadline_first(jobs)

    assert order == ["J1", "J2", "J3", "J4", "J5", "J6"]
    assert late == 1

    # Test 5 — no order does better than EDF
    best = min(
        max(0, max(sum(jobs[x][0] for x in o[: i + 1]) - jobs[j][1] for i, j in enumerate(o)))
        for o in permutations(jobs)
    )
    assert best == 1

    print("Challenge 3 passed!")
