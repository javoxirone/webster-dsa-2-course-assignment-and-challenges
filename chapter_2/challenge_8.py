"""
Challenge 8 — Validate a Binary Search Tree

Time: O(n)
Space: O(h)

Assumption:
Duplicate values are not allowed in the BST.
"""


class Node:
    def __init__(self, value):
        self.value = value
        self.left: Node | None = None
        self.right: Node | None = None


def is_valid_bst(root: Node | None) -> bool:
    def validate(node: Node | None, low, high) -> bool:
        if node is None:
            return True

        if node.value <= low or node.value >= high:
            return False

        return (
            validate(node.left, low, node.value)
            and validate(node.right, node.value, high)
        )

    return validate(root, float("-inf"), float("inf"))


if __name__ == "__main__":
    # Test 1 — valid BST
    #
    #       5
    #      / \
    #     3   8
    #
    root = Node(5)
    root.left = Node(3)
    root.right = Node(8)

    assert is_valid_bst(root) is True


    # Test 2 — invalid BST
    #
    #       5
    #      / \
    #     1   8
    #        / \
    #       4   9
    #
    root = Node(5)
    root.left = Node(1)
    root.right = Node(8)
    root.right.left = Node(4)
    root.right.right = Node(9)

    assert is_valid_bst(root) is False


    # Test 3 — empty tree
    assert is_valid_bst(None) is True


    # Test 4 — single node
    root = Node(10)

    assert is_valid_bst(root) is True


    print("Challenge 8 passed!")
