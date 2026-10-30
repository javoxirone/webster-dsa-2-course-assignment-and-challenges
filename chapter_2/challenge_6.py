"""
Min-Stack in O(1)
Implement a stack that supports push, pop, top, and get_min
in constant time.
Time: O(1) per operation, Space: O(n)
"""


class MinStack:
    def __init__(self):
        self.stack = []
        self.min_stack = []

    def push(self, x: int) -> None:
        self.stack.append(x)

        if self.min_stack:
            self.min_stack.append(min(x, self.min_stack[-1]))
        else:
            self.min_stack.append(x)

    def pop(self) -> int:
        if not self.stack:
            raise IndexError("Stack is empty")

        self.min_stack.pop()
        return self.stack.pop()

    def top(self) -> int:
        if not self.stack:
            raise IndexError("Stack is empty")

        return self.stack[-1]

    def get_min(self) -> int:
        if not self.min_stack:
            raise IndexError("Stack is empty")

        return self.min_stack[-1]


if __name__ == "__main__":
    stack = MinStack()

    stack.push(3)
    stack.push(5)
    stack.push(2)

    assert stack.get_min() == 2
    assert stack.top() == 2

    stack.pop()

    assert stack.get_min() == 3
    assert stack.top() == 5

    stack.push(1)
    stack.push(1)

    assert stack.get_min() == 1

    stack.pop()

    assert stack.get_min() == 1

    print("Challenge 6 passed!")
