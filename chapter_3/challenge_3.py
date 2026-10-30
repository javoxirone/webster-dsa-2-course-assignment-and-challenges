r"""
B-Tree Splits
With t = 3, insert 1 ... 20 into a B-Tree. How many splits?

Answer: 6 splits (each node holds at most 2t - 1 = 5 keys)
insert 6  -> split root [1..5], 3 moves up (new root)
insert 9  -> split [4..8], 6 moves up
insert 12 -> split [7..11], 9 moves up
insert 15 -> split [10..14], 12 moves up
insert 18 -> split [13..17], 15 moves up (root is now full)
insert 19 -> split root [3, 6, 9, 12, 15], 9 moves up (new root)

Final tree:
                      [9]
            /                   \
        [3, 6]                [12, 15]
      /   |    \            /    |     \
 [1,2] [4,5] [7,8]   [10,11] [13,14] [16..20]

Time: O(t log_t n) per insert, Space: O(n)
"""


class BNode:
    def __init__(self, leaf: bool = True):
        self.keys: list = []
        self.children: list[BNode] = []
        self.leaf = leaf


class BTree:
    def __init__(self, t: int):
        if t < 2:
            raise ValueError("Minimum degree must be at least 2")

        self.t = t
        self.root = BNode()
        self.splits: list[str] = []

    def search(self, x: BNode, k):
        i = 0

        while i < len(x.keys) and k > x.keys[i]:
            i += 1

        if i < len(x.keys) and k == x.keys[i]:
            return x, i

        if x.leaf:
            return None

        return self.search(x.children[i], k)

    def split_child(self, x: BNode, i: int) -> None:
        t, y = self.t, x.children[i]
        z = BNode(leaf=y.leaf)

        self.splits.append(f"split {y.keys}, {y.keys[t - 1]} moves up")

        x.keys.insert(i, y.keys[t - 1])
        x.children.insert(i + 1, z)

        z.keys, y.keys = y.keys[t:], y.keys[: t - 1]

        if not y.leaf:
            z.children, y.children = y.children[t:], y.children[:t]

    def insert(self, k) -> None:
        r = self.root

        if len(r.keys) == 2 * self.t - 1:
            s = BNode(leaf=False)
            s.children.append(r)
            self.root = s
            self.split_child(s, 0)

        self._insert_nonfull(self.root, k)

    def _insert_nonfull(self, x: BNode, k) -> None:
        i = len(x.keys) - 1

        if x.leaf:
            x.keys.append(k)
            x.keys.sort()
            return

        while i >= 0 and k < x.keys[i]:
            i -= 1

        i += 1

        if len(x.children[i].keys) == 2 * self.t - 1:
            self.split_child(x, i)

            if k > x.keys[i]:
                i += 1

        self._insert_nonfull(x.children[i], k)


def levels(root: BNode) -> list[list[list]]:
    result = []
    level = [root]

    while level:
        result.append([node.keys for node in level])
        level = [child for node in level for child in node.children]

    return result


if __name__ == "__main__":
    # Test 1 — the exercise: t = 3, insert 1 ... 20
    tree = BTree(3)

    for key in range(1, 21):
        tree.insert(key)

    for split in tree.splits:
        print(split)

    assert len(tree.splits) == 6
    assert levels(tree.root) == [
        [[9]],
        [[3, 6], [12, 15]],
        [[1, 2], [4, 5], [7, 8], [10, 11], [13, 14], [16, 17, 18, 19, 20]],
    ]

    for key in range(1, 21):
        assert tree.search(tree.root, key) is not None

    assert tree.search(tree.root, 21) is None

    # Test 2 — lecture example: t = 2, insert 10, 20, ... 100
    tree = BTree(2)

    for key in range(10, 101, 10):
        tree.insert(key)

    assert levels(tree.root) == [
        [[40]],
        [[20], [60, 80]],
        [[10], [30], [50], [70], [90, 100]],
    ]

    print("Challenge 3 passed!")
