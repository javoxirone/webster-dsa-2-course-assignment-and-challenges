"""
Huffman Coding
Repeatedly merge the two least frequent nodes (min-heap) until one
tree is left. Left edge = 0, right edge = 1.

Answer:
a=5, b=9, c=12, d=13, e=16, f=45
merge 5 + 9    = 14
merge 12 + 13  = 25
merge 14 + 16  = 30
merge 25 + 30  = 55
merge 45 + 55  = 100

f=0, c=100, d=101, e=111, a=1100, b=1101
total = 45*1 + 12*3 + 13*3 + 16*3 + 5*4 + 9*4 = 224 bits
fixed 3-bit codes = 300 bits, so 25% smaller.
"cafe" -> 100 1100 0 111 = 10011000111

Practice: A=3, B=2, C=1, D=1 -> A=0, B=10, C=110, D=111 -> 13 bits
Knowledge check: A=40, B=30, C=20, D=10 -> lengths 1, 2, 3, 3 -> 190 bits

Time: O(n log n), Space: O(n)
"""

import heapq


def huffman_codes(freq: dict) -> dict:
    heap = [[w, i, s] for i, (s, w) in enumerate(freq.items())]
    heapq.heapify(heap)
    counter = len(heap)

    while len(heap) > 1:
        a = heapq.heappop(heap)
        b = heapq.heappop(heap)
        heapq.heappush(heap, [a[0] + b[0], counter, (a, b)])
        counter += 1

    codes = {}

    def walk(node, path):
        if isinstance(node[2], str):
            codes[node[2]] = path or "0"
        else:
            walk(node[2][0], path + "0")
            walk(node[2][1], path + "1")

    walk(heap[0], "")

    return codes


def total_bits(freq: dict, codes: dict) -> int:
    return sum(freq[s] * len(codes[s]) for s in freq)


def encode(text: str, codes: dict) -> str:
    return "".join(codes[ch] for ch in text)


def decode(bits: str, codes: dict) -> str:
    reverse = {code: s for s, code in codes.items()}
    result, current = [], ""

    for b in bits:
        current += b
        if current in reverse:
            result.append(reverse[current])
            current = ""

    return "".join(result)


if __name__ == "__main__":
    # Test 1 — lecture example
    freq = {"a": 5, "b": 9, "c": 12, "d": 13, "e": 16, "f": 45}
    codes = huffman_codes(freq)

    for s in sorted(codes):
        print(s, codes[s])

    assert codes == {"a": "1100", "b": "1101", "c": "100", "d": "101", "e": "111", "f": "0"}
    assert total_bits(freq, codes) == 224
    assert sum(freq.values()) * 3 == 300

    # Test 2 — encode and decode "cafe"
    assert encode("cafe", codes) == "10011000111"
    assert decode("10011000111", codes) == "cafe"

    # Test 3 — prefix property: no code starts another one
    for x in codes.values():
        for y in codes.values():
            assert x == y or not y.startswith(x)

    # Test 4 — practice question
    freq = {"A": 3, "B": 2, "C": 1, "D": 1}
    codes = huffman_codes(freq)

    assert codes == {"A": "0", "B": "10", "C": "110", "D": "111"}
    assert total_bits(freq, codes) == 13

    # Test 5 — knowledge check: 190 bits instead of 200
    freq = {"A": 40, "B": 30, "C": 20, "D": 10}
    codes = huffman_codes(freq)

    assert sorted(len(c) for c in codes.values()) == [1, 2, 3, 3]
    assert total_bits(freq, codes) == 190

    # Test 6 — single symbol still gets a code
    assert huffman_codes({"x": 7}) == {"x": "0"}

    print("Challenge 2 passed!")
