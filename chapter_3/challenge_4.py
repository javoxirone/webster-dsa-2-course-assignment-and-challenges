r"""
Build a Max-Heap
Build a max-heap from [15, 3, 17, 10, 84, 19, 6, 22, 9].
Sink down every non-leaf node, starting from the last one
and moving back to the root.

Answer:
start   15  3 17 10 84 19  6 22  9
i = 3   15  3 17 22 84 19  6 10  9   (10 swaps with 22)
i = 2   15  3 19 22 84 17  6 10  9   (17 swaps with 19)
i = 1   15 84 19 22  3 17  6 10  9   (3 swaps with 84)
i = 0   84 22 19 15  3 17  6 10  9   (15 sinks 2 levels)

Result:
             84
           /    \
         22      19
        /  \    /  \
      15    3  17   6
     /  \
   10    9

Time: O(n), Space: O(1)
"""


def sink_down(a: list, n: int, i: int) -> None:
    while True:
        l, r, m = 2 * i + 1, 2 * i + 2, i

        if l < n and a[l] > a[m]:
            m = l
        if r < n and a[r] > a[m]:
            m = r

        if m == i:
            break

        a[i], a[m] = a[m], a[i]
        i = m


def build_max_heap(a: list) -> list:
    n = len(a)

    for i in range(n // 2 - 1, -1, -1):
        sink_down(a, n, i)

    return a


def is_max_heap(a: list) -> bool:
    for i in range(1, len(a)):
        if a[i] > a[(i - 1) // 2]:
            return False

    return True


if __name__ == "__main__":
    # Test 1 — the exercise
    heap = build_max_heap([15, 3, 17, 10, 84, 19, 6, 22, 9])

    assert heap == [84, 22, 19, 15, 3, 17, 6, 10, 9]
    assert is_max_heap(heap)

    # Test 2 — already a max-heap stays the same
    assert build_max_heap([9, 8, 7, 1, 4, 2]) == [9, 8, 7, 1, 4, 2]

    # Test 3 — sorted ascending input
    heap = build_max_heap([1, 2, 3, 4, 5, 6, 7])

    assert heap[0] == 7
    assert is_max_heap(heap)

    # Test 4 — edge cases
    assert build_max_heap([]) == []
    assert build_max_heap([42]) == [42]

    print("Challenge 4 passed!")
