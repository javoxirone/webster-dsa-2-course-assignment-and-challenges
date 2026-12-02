"""
Mini Challenge: LRU Cache
Turn the book's page cache into a bounded cache. When it is full,
throw away the Least Recently Used page.
Use a dict (key -> node) plus a doubly linked list (most recent
at the front, least recent at the back). Measure the hit rate.

Answer:
capacity 2, requests: a b a c b
a -> miss  [a]
b -> miss  [b a]
a -> hit   [a b]
c -> miss  [c a]      b is evicted (least recently used)
b -> miss  [b c]      a is evicted
hits = 1, hit rate = 1 / 5 = 20%

Both get and put are O(1): the dict finds the node, the linked list
moves or removes it without shifting anything.

Time: O(1) per request, Space: O(capacity)
"""

import random


class Node:
    def __init__(self, key=None, value=None):
        self.key = key
        self.value = value
        self.prev: Node | None = None
        self.next: Node | None = None


class LRUCache:
    def __init__(self, capacity: int):
        self.capacity = capacity
        self.map: dict = {}

        # dummy head and tail so we never check for None
        self.head = Node()
        self.tail = Node()
        self.head.next = self.tail
        self.tail.prev = self.head

        self.hits = 0
        self.misses = 0

    def _remove(self, node: Node) -> None:
        node.prev.next = node.next
        node.next.prev = node.prev

    def _add_front(self, node: Node) -> None:
        node.next = self.head.next
        node.prev = self.head
        self.head.next.prev = node
        self.head.next = node

    def get(self, key):
        if key not in self.map:
            return None

        node = self.map[key]
        self._remove(node)
        self._add_front(node)

        return node.value

    def put(self, key, value) -> None:
        if key in self.map:
            node = self.map[key]
            node.value = value
            self._remove(node)
            self._add_front(node)
            return

        if len(self.map) == self.capacity:
            lru = self.tail.prev
            self._remove(lru)
            del self.map[lru.key]

        node = Node(key, value)
        self.map[key] = node
        self._add_front(node)

    def keys(self) -> list:
        result = []
        node = self.head.next

        while node is not self.tail:
            result.append(node.key)
            node = node.next

        return result

    def get_page(self, url: str) -> str:
        page = self.get(url)

        if page is not None:
            self.hits += 1
            return page

        self.misses += 1
        page = f"<html>{url}</html>"
        self.put(url, page)

        return page

    def hit_rate(self) -> float:
        total = self.hits + self.misses
        return self.hits / total if total else 0.0


if __name__ == "__main__":
    # Test 1 — the trace above
    cache = LRUCache(2)

    for url in ["a", "b", "a", "c", "b"]:
        cache.get_page(url)

    assert cache.hits == 1 and cache.misses == 4
    assert cache.hit_rate() == 0.2
    assert cache.keys() == ["b", "c"]

    # Test 2 — put / get behaviour
    cache = LRUCache(3)
    cache.put(1, "one")
    cache.put(2, "two")
    cache.put(3, "three")
    cache.get(1)            # 1 becomes most recent
    cache.put(4, "four")    # evicts 2

    assert cache.get(2) is None
    assert cache.keys() == [4, 1, 3]

    cache.put(3, "THREE")   # update moves 3 to the front
    assert cache.keys() == [3, 4, 1]
    assert cache.get(3) == "THREE"

    # Test 3 — hit rate against capacity (5,000 requests over 200 pages,
    # popular pages are asked for more often)
    random.seed(1)
    pages = [f"/page{i}" for i in range(200)]
    weights = [1 / (i + 1) for i in range(200)]
    requests = random.choices(pages, weights=weights, k=5000)

    rates = []
    for capacity in [5, 20, 50, 100, 200]:
        cache = LRUCache(capacity)
        for url in requests:
            cache.get_page(url)
        rates.append(cache.hit_rate())
        print(f"capacity {capacity:>3}: hit rate {cache.hit_rate():.0%}")

    assert rates == sorted(rates)              # bigger cache, more hits
    # everything fits: only the first visit of each page is a miss
    assert rates[-1] == (5000 - len(set(requests))) / 5000

    print("Challenge 5 passed!")
