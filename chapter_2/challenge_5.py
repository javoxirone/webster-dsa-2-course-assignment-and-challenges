"""
Detect a Cycle
Given the head of a linked list, determine whether the list contains
a cycle using Floyd's cycle detection algorithm.
Time: O(n), Space: O(1)
"""


class Node:
    def __init__(self, value: int):
        self.value = value
        self.next: Node | None = None


def has_cycle(head: Node | None) -> bool:
    slow = head
    fast = head

    while fast is not None and fast.next is not None:
        slow = slow.next
        fast = fast.next.next

        if slow is fast:
            return True

    return False


if __name__ == "__main__":
    # Normal list without cycle
    a = Node(1)
    b = Node(2)
    c = Node(3)

    a.next = b
    b.next = c

    assert has_cycle(a) is False

    # List with cycle
    d = Node(1)
    e = Node(2)
    f = Node(3)
    g = Node(4)

    d.next = e
    e.next = f
    f.next = g
    g.next = e

    assert has_cycle(d) is True

    # Empty list
    assert has_cycle(None) is False

    # Single node without cycle
    single = Node(1)
    assert has_cycle(single) is False

    # Single node with self-loop
    loop = Node(1)
    loop.next = loop

    assert has_cycle(loop) is True

    print("Challenge 5 passed!")
