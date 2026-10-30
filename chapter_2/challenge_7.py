"""
Implement a Dynamic Array
Build a growable array using a fixed-size backing array.
Capacity doubles whenever the array becomes full.
Append: O(1) amortized, Get/Set: O(1), Space: O(n)
"""

import ctypes


class DynamicArray:
    def __init__(self, capacity: int = 2):
        if capacity < 1:
            raise ValueError("Capacity must be at least 1")

        self.size = 0
        self.capacity = capacity
        self.array = self._make_array(self.capacity)

    def _make_array(self, capacity: int):
        return (capacity * ctypes.py_object)()

    def append(self, x) -> None:
        if self.size == self.capacity:
            self._resize()

        self.array[self.size] = x
        self.size += 1

    def _resize(self) -> None:
        new_capacity = self.capacity * 2
        new_array = self._make_array(new_capacity)

        for i in range(self.size):
            new_array[i] = self.array[i]

        self.array = new_array
        self.capacity = new_capacity

    def get(self, i: int):
        if i < 0 or i >= self.size:
            raise IndexError("Index out of range")

        return self.array[i]

    def set(self, i: int, x) -> None:
        if i < 0 or i >= self.size:
            raise IndexError("Index out of range")

        self.array[i] = x


if __name__ == "__main__":
    arr = DynamicArray()

    arr.append(10)
    arr.append(20)

    assert arr.size == 2
    assert arr.capacity == 2
    assert arr.get(0) == 10
    assert arr.get(1) == 20

    # Causes capacity to double from 2 to 4
    arr.append(30)

    assert arr.size == 3
    assert arr.capacity == 4
    assert arr.get(2) == 30

    arr.set(1, 99)

    assert arr.get(1) == 99

    # Another resize
    arr.append(40)
    arr.append(50)

    assert arr.size == 5
    assert arr.capacity == 8
    assert arr.get(4) == 50

    print("Challenge 7 passed!")
