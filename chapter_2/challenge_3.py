"""
Reverse a linked list
Given the head of a singly linked list, reverse the list, and return the reversed list.
Time: O(n), Space: O(1)
"""


class Node:
    def __init__(self, value):
        self.value = value
        self.next: Node | None = None


def reverse_list(head: Node | None) -> Node | None:
    prev = None
    curr = head

    while curr is not None:
        next_node = curr.next

        curr.next = prev

        prev = curr
        curr = next_node

    return prev


def to_list(head: Node | None) -> list:
    result = []

    while head is not None:
        result.append(head.value)
        head = head.next

    return result


if __name__ == "__main__":
    # Test 1: 1 -> 2 -> 3
    n1 = Node(1)
    n2 = Node(2)
    n3 = Node(3)

    n1.next = n2
    n2.next = n3

    head = reverse_list(n1)

    assert to_list(head) == [3, 2, 1]

    # Test 2: one node
    n1 = Node(10)

    head = reverse_list(n1)

    assert to_list(head) == [10]

    # Test 3: empty list
    head = reverse_list(None)

    assert to_list(head) == []

    # Test 4: four nodes
    a = Node(1)
    b = Node(2)
    c = Node(3)
    d = Node(4)

    a.next = b
    b.next = c
    c.next = d

    head = reverse_list(a)

    assert to_list(head) == [4, 3, 2, 1]

    print("Challenge 3 passed!")
