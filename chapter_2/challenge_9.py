"""
First & Last Position
Given a sorted array and a target, return the first and last
index where the target appears.
Time: O(log n), Space: O(1)
"""


def search_range(nums: list[int], target: int) -> tuple[int, int]:
    def find_first() -> int:
        left = 0
        right = len(nums) - 1
        result = -1

        while left <= right:
            mid = (left + right) // 2

            if nums[mid] == target:
                result = mid
                right = mid - 1
            elif nums[mid] < target:
                left = mid + 1
            else:
                right = mid - 1

        return result

    def find_last() -> int:
        left = 0
        right = len(nums) - 1
        result = -1

        while left <= right:
            mid = (left + right) // 2

            if nums[mid] == target:
                result = mid
                left = mid + 1
            elif nums[mid] < target:
                left = mid + 1
            else:
                right = mid - 1

        return result

    return find_first(), find_last()


if __name__ == "__main__":
    assert search_range([5, 7, 7, 8, 8, 8, 10], 8) == (3, 5)
    assert search_range([5, 7, 7, 8, 8, 10], 6) == (-1, -1)
    assert search_range([1], 1) == (0, 0)
    assert search_range([], 5) == (-1, -1)
    assert search_range([2, 2, 2, 2, 2], 2) == (0, 4)

    print("Challenge 9 passed!")
