r"""
Red-Black Tree Insert
Insert 41, 38, 31, 12, 19, 8 into a Red-Black tree.

Answer:
insert 41 -> root, coloured black
insert 38 -> parent 41 is black, nothing to fix
insert 31 -> uncle black, line -> Case 3: rotate right at 41
insert 12 -> uncle 41 red -> Case 1: recolour, root stays black
insert 19 -> uncle black, triangle -> Case 2: rotate left at 12,
             then Case 3: rotate right at 31
insert 8  -> uncle 31 red -> Case 1: recolour

Final tree (B = black, R = red):
           38B
          /   \
       19R     41B
      /   \
    12B    31B
    /
  8R

Time: O(log n) per insert, Space: O(n)
"""

RED, BLACK = 0, 1


class Node:
    def __init__(self, key):
        self.key = key
        self.color = RED
        self.left: Node | None = None
        self.right: Node | None = None
        self.parent: Node | None = None


class RedBlackTree:
    def __init__(self):
        self.root: Node | None = None
        self.log: list[str] = []

    def left_rotate(self, x: Node) -> None:
        y = x.right

        x.right = y.left
        if y.left:
            y.left.parent = x

        y.parent = x.parent
        if x.parent is None:
            self.root = y
        elif x is x.parent.left:
            x.parent.left = y
        else:
            x.parent.right = y

        y.left = x
        x.parent = y

    def right_rotate(self, x: Node) -> None:
        y = x.left

        x.left = y.right
        if y.right:
            y.right.parent = x

        y.parent = x.parent
        if x.parent is None:
            self.root = y
        elif x is x.parent.right:
            x.parent.right = y
        else:
            x.parent.left = y

        y.right = x
        x.parent = y

    def insert(self, key) -> None:
        z = Node(key)
        y, x = None, self.root

        while x:
            y = x
            x = x.left if key < x.key else x.right

        z.parent = y

        if y is None:
            self.root = z
        elif key < y.key:
            y.left = z
        else:
            y.right = z

        self._fixup(z)

    def _fixup(self, z: Node) -> None:
        while z.parent and z.parent.color == RED:
            p, g = z.parent, z.parent.parent

            if p is g.left:
                u = g.right

                if u and u.color == RED:
                    self.log.append(f"Case 1: recolour at {g.key}")
                    p.color = u.color = BLACK
                    g.color = RED
                    z = g
                else:
                    if z is p.right:
                        self.log.append(f"Case 2: rotate left at {p.key}")
                        z = p
                        self.left_rotate(z)
                        p = z.parent

                    self.log.append(f"Case 3: rotate right at {g.key}")
                    p.color, g.color = BLACK, RED
                    self.right_rotate(g)
            else:
                u = g.left

                if u and u.color == RED:
                    self.log.append(f"Case 1: recolour at {g.key}")
                    p.color = u.color = BLACK
                    g.color = RED
                    z = g
                else:
                    if z is p.left:
                        self.log.append(f"Case 2: rotate right at {p.key}")
                        z = p
                        self.right_rotate(z)
                        p = z.parent

                    self.log.append(f"Case 3: rotate left at {g.key}")
                    p.color, g.color = BLACK, RED
                    self.left_rotate(g)

        self.root.color = BLACK


def black_height(node: Node | None) -> int:
    # Returns -1 if the subtree breaks rule 4 or rule 5
    if node is None:
        return 1

    if node.color == RED:
        for child in (node.left, node.right):
            if child and child.color == RED:
                return -1

    left = black_height(node.left)
    right = black_height(node.right)

    if left == -1 or right == -1 or left != right:
        return -1

    return left + (1 if node.color == BLACK else 0)


def is_valid_rb(tree: RedBlackTree) -> bool:
    if tree.root is None:
        return True

    return tree.root.color == BLACK and black_height(tree.root) != -1


def level_order(root: Node | None) -> list[str]:
    result = []
    queue = [root] if root else []

    while queue:
        node = queue.pop(0)
        result.append(f"{node.key}{'R' if node.color == RED else 'B'}")

        if node.left:
            queue.append(node.left)
        if node.right:
            queue.append(node.right)

    return result


if __name__ == "__main__":
    # Test 1 — the exercise: 41, 38, 31, 12, 19, 8
    tree = RedBlackTree()

    for key in [41, 38, 31, 12, 19, 8]:
        tree.insert(key)
        assert is_valid_rb(tree)

    for step in tree.log:
        print(step)

    assert tree.log == [
        "Case 3: rotate right at 41",
        "Case 1: recolour at 38",
        "Case 2: rotate left at 12",
        "Case 3: rotate right at 31",
        "Case 1: recolour at 19",
    ]
    assert level_order(tree.root) == ["38B", "19R", "41B", "12B", "31B", "8R"]

    # Test 2 — lecture example: 10, 20, 30, 15, 25, 12
    tree = RedBlackTree()

    for key in [10, 20, 30, 15, 25, 12]:
        tree.insert(key)
        assert is_valid_rb(tree)

    assert level_order(tree.root) == ["20B", "12B", "30B", "10R", "15R", "25R"]

    # Test 3 — sorted input still stays valid and short
    tree = RedBlackTree()

    for key in range(1, 101):
        tree.insert(key)

    assert is_valid_rb(tree)

    print("Challenge 2 passed!")
