"""
Why Is a New Red-Black Node Coloured Red?

Answer:
Rule 5 says every path from a node down to a NIL has the same
number of black nodes. A new node always replaces a NIL leaf.

- If the new node were BLACK, the path through it would get one
  extra black node, so rule 5 breaks for every ancestor. That is
  hard to fix.
- If the new node is RED, black counts do not change. Only rule 4
  (no red node with a red child) can break, and only when the
  parent is red. That is fixed locally with recolouring and at
  most 2 rotations.

Demonstration below: insert 5 under 10 in the lecture tree
(20B, 10B, 30B, 15R) once as black and once as red.

Time: O(n) to check the rules, Space: O(h)
"""

RED, BLACK = 0, 1


class Node:
    def __init__(self, key, color: int):
        self.key = key
        self.color = color
        self.left: Node | None = None
        self.right: Node | None = None


def black_height(node: Node | None) -> int:
    # Returns -1 if paths below node have different black counts
    if node is None:
        return 1

    left = black_height(node.left)
    right = black_height(node.right)

    if left == -1 or right == -1 or left != right:
        return -1

    return left + (1 if node.color == BLACK else 0)


def has_red_red(node: Node | None) -> bool:
    if node is None:
        return False

    if node.color == RED:
        for child in (node.left, node.right):
            if child and child.color == RED:
                return True

    return has_red_red(node.left) or has_red_red(node.right)


def build_lecture_tree() -> Node:
    #
    #        20B
    #       /   \
    #     10B    30B
    #       \
    #       15R
    #
    root = Node(20, BLACK)
    root.left = Node(10, BLACK)
    root.right = Node(30, BLACK)
    root.left.right = Node(15, RED)

    return root


if __name__ == "__main__":
    # Test 1 — the starting tree is valid
    root = build_lecture_tree()

    assert black_height(root) == 3
    assert has_red_red(root) is False

    # Test 2 — new node coloured BLACK breaks rule 5
    root = build_lecture_tree()
    root.left.left = Node(5, BLACK)

    assert black_height(root) == -1

    # Test 3 — new node coloured RED keeps rule 5 (and rule 4 here)
    root = build_lecture_tree()
    root.left.left = Node(5, RED)

    assert black_height(root) == 3
    assert has_red_red(root) is False

    # Test 4 — RED under a red parent: rule 5 still holds,
    # only rule 4 breaks, which the fix-up can repair locally
    root = build_lecture_tree()
    root.left.right.left = Node(12, RED)

    assert black_height(root) == 3
    assert has_red_red(root) is True

    print("Challenge 5 passed!")
