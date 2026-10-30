"""
Two Sum
Given an array of integers nums and an integer target, return indices of the two numbers such that they add up to target.
Time: O(n), Space: O(n)
"""


def two_sum(nums: list[int], target: int) -> tuple[int, int]:
    seen = {}

    for i, num in enumerate(nums):
        complement = target - num

        if complement in seen:
            return seen[complement], i

        seen[num] = i

    raise ValueError("No valid pair found")


if __name__ == "__main__":
    assert two_sum([2, 7, 11, 15], 9) == (0, 1)
    assert two_sum([3, 2, 4], 6) == (1, 2)
    assert two_sum([-3, 4, 3, 90], 0) == (0, 2)
    assert two_sum([0, 4, 3, 0], 0) == (0, 3)

    print("Challenge 2 passed!")
