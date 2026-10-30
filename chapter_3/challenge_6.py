"""
Largest Key of a Min-Heap
Where can the largest key of a min-heap be?

Answer:
Always in a leaf. Every parent is smaller or equal to its children,
so a node that has a child cannot be the strict maximum.
In the array form the leaves are indices n // 2 ... n - 1, so we
only need to scan the second half of the array.
It can be any leaf, because siblings and cousins have no order.

Time: O(n), Space: O(1)
"""

import heapq
import random


def find_max_in_min_heap(a: list[int]) -> int:
    if not a:
        raise ValueError("Heap is empty")

    n = len(a)
    largest = a[n // 2]

    for i in range(n // 2 + 1, n):
        if a[i] > largest:
            largest = a[i]

    return largest


def is_leaf(i: int, n: int) -> bool:
    return 2 * i + 1 >= n


if __name__ == "__main__":
    # Test 1 — lecture min-heap
    heap = [2, 5, 3, 9, 6, 8, 7, 12, 10]

    assert find_max_in_min_heap(heap) == 12
    assert is_leaf(heap.index(12), len(heap))

    # Test 2 — single element
    assert find_max_in_min_heap([7]) == 7

    # Test 3 — the maximum can be in a leaf on the last level or not
    assert find_max_in_min_heap([1, 2, 9, 3]) == 9  # index 2, level 1
    assert find_max_in_min_heap([1, 2, 3, 9]) == 9  # index 3, level 2

    # Test 4 — random heaps: the maximum is always in a leaf
    for _ in range(1000):
        heap = [random.randint(0, 100) for _ in range(random.randint(1, 50))]
        heapq.heapify(heap)

        largest = max(heap)

        assert find_max_in_min_heap(heap) == largest
        assert any(
            heap[i] == largest and is_leaf(i, len(heap))
            for i in range(len(heap))
        )

    # Test 5 — empty heap
    try:
        find_max_in_min_heap([])
        assert False
    except ValueError:
        pass

    print("Challenge 6 passed!")
