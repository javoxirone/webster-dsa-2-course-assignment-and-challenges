"""
Implement a queue using two stacks.

Time:
enqueue: O(1)
dequeue: amortized O(1), worst-case O(n)
Space: O(n)
"""


class QueueFromStacks:
    def __init__(self):
        self.in_stack = []
        self.out_stack = []

    def enqueue(self, x) -> None:
        self.in_stack.append(x)

    def dequeue(self):
        if not self.out_stack:
            while self.in_stack:
                self.out_stack.append(self.in_stack.pop())

        if not self.out_stack:
            raise IndexError("Queue is empty")

        return self.out_stack.pop()


if __name__ == "__main__":
    # Test 1
    queue = QueueFromStacks()

    queue.enqueue(1)
    queue.enqueue(2)
    queue.enqueue(3)

    assert queue.dequeue() == 1
    assert queue.dequeue() == 2
    assert queue.dequeue() == 3

    # Test 2
    queue = QueueFromStacks()

    queue.enqueue(10)
    queue.enqueue(20)

    assert queue.dequeue() == 10

    queue.enqueue(30)

    assert queue.dequeue() == 20
    assert queue.dequeue() == 30

    # Test 3
    queue = QueueFromStacks()

    queue.enqueue(100)

    assert queue.dequeue() == 100

    # Test 4
    queue = QueueFromStacks()

    try:
        queue.dequeue()
        assert False
    except IndexError:
        pass

    print("Challenge 4 passed!")
