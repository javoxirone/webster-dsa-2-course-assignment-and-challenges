"""
Build the Book's Hash Table
Array + hash function + linked lists (separate chaining).
Support put, get and delete, and check it against Python's dict.

Answer:
put  -> hash the key, walk the list in that slot, update or add a node
get  -> hash the key, walk only that one list
del  -> hash the key, unlink the node from that list

A collision does not overwrite anything: both keys live in the
same list, so the cost depends on one list, not on the whole table.

Time: O(1) average, O(n) worst, Space: O(n)
"""

import random


class ListNode:
    def __init__(self, key, value, next=None):
        self.key = key
        self.value = value
        self.next = next


class HashTable:
    def __init__(self, size: int = 7):
        self.size = size
        self.slots: list[ListNode | None] = [None] * size
        self.count = 0

    def _index(self, key) -> int:
        return hash(key) % self.size

    def put(self, key, value) -> None:
        i = self._index(key)
        node = self.slots[i]

        while node:
            if node.key == key:
                node.value = value
                return
            node = node.next

        self.slots[i] = ListNode(key, value, self.slots[i])
        self.count += 1

    def get(self, key, default=None):
        node = self.slots[self._index(key)]

        while node:
            if node.key == key:
                return node.value
            node = node.next

        return default

    def delete(self, key) -> bool:
        i = self._index(key)
        prev, node = None, self.slots[i]

        while node:
            if node.key == key:
                if prev:
                    prev.next = node.next
                else:
                    self.slots[i] = node.next
                self.count -= 1
                return True

            prev, node = node, node.next

        return False

    def __len__(self) -> int:
        return self.count

    def __contains__(self, key) -> bool:
        marker = object()
        return self.get(key, marker) is not marker


if __name__ == "__main__":
    # Test 1 — grocery prices from the lecture
    book = HashTable()
    book.put("apple", 0.67)
    book.put("milk", 1.49)
    book.put("avocado", 1.49)

    assert book.get("avocado") == 1.49
    assert book.get("bread") is None
    assert "milk" in book
    assert len(book) == 3

    # Test 2 — update and delete
    book.put("milk", 1.59)
    assert book.get("milk") == 1.59
    assert len(book) == 3

    assert book.delete("apple") is True
    assert book.delete("apple") is False
    assert "apple" not in book
    assert len(book) == 2

    # Test 3 — forced collisions: a table with one slot is one long list
    one = HashTable(size=1)
    for word in ["a", "b", "c", "d"]:
        one.put(word, word.upper())

    assert [one.get(w) for w in "abcd"] == ["A", "B", "C", "D"]
    one.delete("c")
    assert one.get("c") is None and one.get("d") == "D"

    # Test 4 — random operations, compared with dict
    random.seed(5)
    table, reference = HashTable(size=11), {}

    for _ in range(2000):
        key = random.randint(0, 100)
        op = random.choice(["put", "get", "delete"])

        if op == "put":
            table.put(key, key * 2)
            reference[key] = key * 2
        elif op == "get":
            assert table.get(key) == reference.get(key)
        else:
            assert table.delete(key) == (reference.pop(key, None) is not None)

        assert len(table) == len(reference)

    print("Challenge 3 passed!")
