r"""
AVL Insert with Rotations
Insert 50, 40, 30, 20, 10 into an AVL tree. Name every rotation.

Answer:
insert 30 -> BF(50) = +2, LL case -> rotate right at 50
insert 10 -> BF(30) = +2, LL case -> rotate right at 30

Final tree:
        40
       /  \
     20    50
    /  \
  10    30

Time: O(log n) per insert, Space: O(n)
"""


class Node:
    def __init__(self, key):
        self.key = key
        self.left: Node | None = None
        self.right: Node | None = None
        self.height = 1


def h(node: Node | None) -> int:
    return node.height if node else 0


def bf(node: Node) -> int:
    return h(node.left) - h(node.right)


def update(node: Node) -> None:
    node.height = 1 + max(h(node.left), h(node.right))


def rotate_right(z: Node) -> Node:
    y = z.left

    z.left, y.right = y.right, z

    update(z)
    update(y)

    return y


def rotate_left(z: Node) -> Node:
    y = z.right

    z.right, y.left = y.left, z

    update(z)
    update(y)

    return y


def insert(root: Node | None, key, rotations: list[str]) -> Node:
    if root is None:
        return Node(key)

    if key < root.key:
        root.left = insert(root.left, key, rotations)
    else:
        root.right = insert(root.right, key, rotations)

    update(root)

    b = bf(root)

    if b > 1 and key < root.left.key:
        rotations.append(f"LL: rotate right at {root.key}")
        return rotate_right(root)

    if b < -1 and key > root.right.key:
        rotations.append(f"RR: rotate left at {root.key}")
        return rotate_left(root)

    if b > 1:
        rotations.append(
            f"LR: rotate left at {root.left.key}, rotate right at {root.key}"
        )
        root.left = rotate_left(root.left)
        return rotate_right(root)

    if b < -1:
        rotations.append(
            f"RL: rotate right at {root.right.key}, rotate left at {root.key}"
        )
        root.right = rotate_right(root.right)
        return rotate_left(root)

    return root


def level_order(root: Node | None) -> list:
    result = []
    queue = [root] if root else []

    while queue:
        node = queue.pop(0)
        result.append(node.key)

        if node.left:
            queue.append(node.left)
        if node.right:
            queue.append(node.right)

    return result


if __name__ == "__main__":
    # Test 1 — the exercise: 50, 40, 30, 20, 10
    root = None
    rotations = []

    for key in [50, 40, 30, 20, 10]:
        root = insert(root, key, rotations)

    for rotation in rotations:
        print(rotation)

    assert rotations == [
        "LL: rotate right at 50",
        "LL: rotate right at 30",
    ]
    assert level_order(root) == [40, 20, 50, 10, 30]
    assert h(root) == 3

    # Test 2 — lecture example: 10, 20, 30, 40, 50, 25 gives root 30
    root = None
    rotations = []

    for key in [10, 20, 30, 40, 50, 25]:
        root = insert(root, key, rotations)

    assert root.key == 30
    assert level_order(root) == [30, 20, 40, 10, 25, 50]

    # Test 3 — LR case: 30, 10, 20 makes 20 the root
    root = None
    rotations = []

    for key in [30, 10, 20]:
        root = insert(root, key, rotations)

    assert rotations == ["LR: rotate left at 10, rotate right at 30"]
    assert level_order(root) == [20, 10, 30]

    print("Challenge 1 passed!")
