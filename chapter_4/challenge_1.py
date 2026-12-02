"""
Hash Functions A-D (exercises 5.5 - 5.7)
Table of 10 slots. Four hash functions:
A: always 1
B: length of the string
C: first letter (a = 0, b = 1, ...) mod 10
D: letters mapped to primes (a = 2, b = 3, c = 5, ...), summed, mod 10

Compute the slot of every key, count collisions and say which
functions give a good spread.

Answer:
keys                      A           B           C           D
Esther, Ben, Bob, Dan     1, 1, 1, 1  6, 3, 3, 3  4, 1, 1, 3  0, 7, 3, 2
A, AA, AAA, AAAA          1, 1, 1, 1  1, 2, 3, 4  0, 0, 0, 0  2, 4, 6, 8
Maus, Fun Home, Watchmen  1, 1, 1     4, 8, 8     2, 5, 2     3, 7, 5

5.5 -> only D has no collision (C puts Ben and Bob together)
5.6 -> B and D
5.7 -> only D (B: Fun Home / Watchmen, C: Maus / Watchmen)

Time: O(len(key)) per hash, Space: O(1)
"""

SLOTS = 10


def primes(count: int) -> list[int]:
    result = []
    n = 2

    while len(result) < count:
        if all(n % p != 0 for p in result):
            result.append(n)
        n += 1

    return result


LETTER_PRIME = dict(zip("abcdefghijklmnopqrstuvwxyz", primes(26)))


def hash_a(key: str) -> int:
    return 1


def hash_b(key: str) -> int:
    return len(key) % SLOTS


def hash_c(key: str) -> int:
    return (ord(key[0].lower()) - ord("a")) % SLOTS


def hash_d(key: str) -> int:
    total = 0

    for ch in key.lower():
        if ch in LETTER_PRIME:
            total += LETTER_PRIME[ch]

    return total % SLOTS


def collisions(keys: list[str], f) -> int:
    slots = [f(k) for k in keys]
    return len(slots) - len(set(slots))


def good_functions(keys: list[str]) -> list[str]:
    funcs = {"A": hash_a, "B": hash_b, "C": hash_c, "D": hash_d}
    return [name for name, f in funcs.items() if collisions(keys, f) == 0]


if __name__ == "__main__":
    phone_book = ["Esther", "Ben", "Bob", "Dan"]
    batteries = ["A", "AA", "AAA", "AAAA"]
    books = ["Maus", "Fun Home", "Watchmen"]

    for keys in [phone_book, batteries, books]:
        for f in [hash_a, hash_b, hash_c, hash_d]:
            print(f.__name__, [f(k) for k in keys])
        print()

    # Test 1 — 5.5 phone book
    assert [hash_a(k) for k in phone_book] == [1, 1, 1, 1]
    assert [hash_b(k) for k in phone_book] == [6, 3, 3, 3]
    assert [hash_c(k) for k in phone_book] == [4, 1, 1, 3]
    assert [hash_d(k) for k in phone_book] == [0, 7, 3, 2]
    assert good_functions(phone_book) == ["D"]

    # Test 2 — 5.6 battery sizes
    assert [hash_b(k) for k in batteries] == [1, 2, 3, 4]
    assert [hash_c(k) for k in batteries] == [0, 0, 0, 0]
    assert [hash_d(k) for k in batteries] == [2, 4, 6, 8]
    assert good_functions(batteries) == ["B", "D"]

    # Test 3 — 5.7 book titles (space counts for B, ignored for D)
    assert [hash_b(k) for k in books] == [4, 8, 8]
    assert [hash_c(k) for k in books] == [2, 5, 2]
    assert [hash_d(k) for k in books] == [3, 7, 5]
    assert good_functions(books) == ["D"]

    # Test 4 — consistency: same key, same slot
    assert hash_d("Esther") == hash_d("Esther")

    print("Challenge 1 passed!")
