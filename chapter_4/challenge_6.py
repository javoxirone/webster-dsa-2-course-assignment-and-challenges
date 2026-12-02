"""
Stretch: Open Addressing with Linear Probing
No linked lists. On a collision, try the next slot (i + 1) % size.
Deleting leaves a tombstone, so searches do not stop too early.

Answer:
10 slots, Apple, Milk and Bread all hash to slot 3.

Linear probing:
Apple -> 3
Milk  -> 3 taken -> 4
Bread -> 3 taken, 4 taken -> 5
find Bread checks slots 3, 4, 5

Delete Milk: slot 4 becomes a tombstone (not empty).
find Bread still walks 3 -> 4 (tombstone, keep going) -> 5 and finds it.
If slot 4 were just emptied, the search would stop at 4 and miss Bread.

Time: O(1) average at low load, O(n) worst, Space: O(n)
"""

EMPTY = None
TOMBSTONE = object()


class LinearProbingTable:
    def __init__(self, size: int = 10, hash_func=hash):
        self.size = size
        self.slots: list = [EMPTY] * size
        self.hash_func = hash_func
        self.count = 0

    def _probe(self, key):
        i = self.hash_func(key) % self.size

        for _ in range(self.size):
            yield i
            i = (i + 1) % self.size

    def put(self, key, value) -> None:
        first_free = None

        for i in self._probe(key):
            slot = self.slots[i]

            if slot is EMPTY:
                if first_free is None:
                    first_free = i
                break

            if slot is TOMBSTONE:
                if first_free is None:
                    first_free = i
                continue

            if slot[0] == key:
                self.slots[i] = (key, value)
                return

        if first_free is None:
            raise OverflowError("table is full")

        self.slots[first_free] = (key, value)
        self.count += 1

    def _find(self, key) -> int:
        for i in self._probe(key):
            slot = self.slots[i]

            if slot is EMPTY:
                return -1
            if slot is not TOMBSTONE and slot[0] == key:
                return i

        return -1

    def get(self, key, default=None):
        i = self._find(key)
        return self.slots[i][1] if i != -1 else default

    def delete(self, key) -> bool:
        i = self._find(key)

        if i == -1:
            return False

        self.slots[i] = TOMBSTONE
        self.count -= 1

        return True

    def probes(self, key) -> list[int]:
        visited = []

        for i in self._probe(key):
            visited.append(i)
            slot = self.slots[i]

            if slot is EMPTY:
                break
            if slot is not TOMBSTONE and slot[0] == key:
                break

        return visited


if __name__ == "__main__":
    # Test 1 — the lecture example: everything hashes to 3
    table = LinearProbingTable(10, hash_func=lambda key: 3)
    table.put("Apple", 0.67)
    table.put("Milk", 1.49)
    table.put("Bread", 2.10)

    assert table.slots[3][0] == "Apple"
    assert table.slots[4][0] == "Milk"
    assert table.slots[5][0] == "Bread"
    assert table.probes("Bread") == [3, 4, 5]

    # Test 2 — tombstone keeps Bread reachable
    assert table.delete("Milk")
    assert table.slots[4] is TOMBSTONE
    assert table.get("Bread") == 2.10
    assert table.get("Milk") is None

    # Test 3 — the tombstone slot gets reused
    table.put("Eggs", 3.00)
    assert table.slots[4][0] == "Eggs"
    assert table.count == 3

    # Test 4 — wrap around the end of the array
    table = LinearProbingTable(5, hash_func=lambda key: 4)
    table.put("x", 1)
    table.put("y", 2)

    assert table.slots[4][0] == "x"
    assert table.slots[0][0] == "y"
    assert table.get("y") == 2

    # Test 5 — full table
    table = LinearProbingTable(2)
    table.put(1, "a")
    table.put(2, "b")
    table.put(1, "A")   # update still works

    try:
        table.put(3, "c")
        assert False
    except OverflowError:
        pass

    assert table.get(1) == "A"

    # Test 6 — compare with dict
    table, reference = LinearProbingTable(64), {}

    for i in range(40):
        table.put(i * 7, i)
        reference[i * 7] = i

    for i in range(0, 40, 3):
        table.delete(i * 7)
        del reference[i * 7]

    for key in range(0, 300):
        assert table.get(key) == reference.get(key)

    print("Challenge 6 passed!")
