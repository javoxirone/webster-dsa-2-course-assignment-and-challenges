"""
Load Factor and Resizing
load factor = items / slots
Rule of thumb: when the load factor goes above 0.7, double the array
and re-insert every item with the hash function.

Answer:
A table has 12 items in 16 slots -> 12 / 16 = 0.75 > 0.7, so resize.
New size 32 -> 12 / 32 = 0.375.

4-slot table, insert 5 items:
item 1 -> 1/4 = 0.25
item 2 -> 2/4 = 0.50
item 3 -> 3/4 = 0.75 > 0.7 -> double to 8 slots, re-insert
item 4 -> 4/8 = 0.50
item 5 -> 5/8 = 0.625

Why not just copy the old array? The index is hash % size, so when
the size changes most keys belong in a different slot.

Time: O(1) amortized per put (resizes are rare), Space: O(n)
"""


class ResizingHashTable:
    MAX_LOAD = 0.7

    def __init__(self, size: int = 4):
        self.size = size
        self.buckets: list[list] = [[] for _ in range(size)]
        self.count = 0
        self.resizes = 0

    def load_factor(self) -> float:
        return self.count / self.size

    def _bucket(self, key) -> list:
        return self.buckets[hash(key) % self.size]

    def put(self, key, value) -> None:
        bucket = self._bucket(key)

        for pair in bucket:
            if pair[0] == key:
                pair[1] = value
                return

        bucket.append([key, value])
        self.count += 1

        if self.load_factor() > self.MAX_LOAD:
            self._resize(self.size * 2)

    def get(self, key, default=None):
        for k, v in self._bucket(key):
            if k == key:
                return v

        return default

    def _resize(self, new_size: int) -> None:
        old = self.buckets

        self.size = new_size
        self.buckets = [[] for _ in range(new_size)]
        self.resizes += 1

        for bucket in old:
            for key, value in bucket:
                self._bucket(key).append([key, value])


def needs_resize(items: int, slots: int) -> bool:
    return items / slots > 0.7


if __name__ == "__main__":
    # Test 1 — knowledge check: 12 items in 16 slots
    assert 12 / 16 == 0.75
    assert needs_resize(12, 16)
    assert 12 / 32 == 0.375
    assert not needs_resize(12, 32)

    # Test 2 — 4-slot table with 5 items doubles once
    table = ResizingHashTable(size=4)
    sizes = []

    for i in range(1, 6):
        table.put(f"item{i}", i)
        sizes.append(table.size)

    assert sizes == [4, 4, 8, 8, 8]
    assert table.resizes == 1
    assert table.load_factor() == 5 / 8
    assert all(table.get(f"item{i}") == i for i in range(1, 6))

    # Test 3 — load factor never stays above 0.7
    table = ResizingHashTable(size=8)

    for i in range(10_000):
        table.put(i, str(i))
        assert table.load_factor() <= 0.7

    assert table.size == 16384
    assert table.get(9999) == "9999"

    # Test 4 — updating a key does not change the count
    table.put(5, "five")
    assert table.count == 10_000
    assert table.get(5) == "five"

    print("Challenge 4 passed!")
