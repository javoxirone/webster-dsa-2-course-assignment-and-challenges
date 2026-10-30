"""
Valid Parentheses
Given a string s containing just the characters '(', ')', '{', '}', '[' and ']', determine if the input string is valid.
An input string is valid if:
1. Open brackets must be closed by the same type of brackets.
2. Open brackets must be closed in the correct order.
3. Every close bracket has a corresponding open bracket of the same type.
Time: O(n), Space: O(n)
"""


def is_balanced(s: str) -> bool:
    stack = []

    pairs = {
        ")": "(",
        "]": "[",
        "}": "{",
    }

    opening = {"(", "[", "{"}

    for char in s:
        if char in opening:
            stack.append(char)

        elif char in pairs:
            if not stack:
                return False

            top = stack.pop()

            if top != pairs[char]:
                return False

    return len(stack) == 0


if __name__ == "__main__":
    assert is_balanced("(a[b]{c})") is True
    assert is_balanced("([)]") is False
    assert is_balanced("((") is False
    assert is_balanced("") is True
    assert is_balanced("hello world") is True
    assert is_balanced(")") is False

    print("Challenge 1 passed!")
