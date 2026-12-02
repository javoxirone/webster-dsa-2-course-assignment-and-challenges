"""
Coin Change
Make an amount with the fewest coins. Greedy rule: take the largest
coin that still fits, subtract it, repeat until 0.

Answer:
67 with {25, 10, 5, 1}:
67 -> 25 -> 42 -> 25 -> 17 -> 10 -> 7 -> 5 -> 2 -> 1 -> 1 -> 1 -> 0
6 coins: 25 + 25 + 10 + 5 + 1 + 1

91 with {25, 10, 5, 1}: 25 + 25 + 25 + 10 + 5 + 1 = 6 coins
41 with {25, 10, 5, 1}: 25 + 10 + 5 + 1 = 4 coins

Greedy fails for {1, 3, 4} and amount 6:
greedy  -> 4 + 1 + 1 = 3 coins
optimal -> 3 + 3     = 2 coins (dynamic programming)
best[a] = 1 + min(best[a - c]) over coins c <= a

Time: O(k) greedy after sorting, O(amount * k) DP, Space: O(amount)
"""

INF = float("inf")


def coin_change(coins: list[int], amount: int) -> list[int]:
    result = []

    for c in sorted(coins, reverse=True):
        while amount >= c:
            amount -= c
            result.append(c)

    return result


def min_coins_dp(coins: list[int], amount: int) -> int:
    best = [0] + [INF] * amount

    for a in range(1, amount + 1):
        for c in coins:
            if c <= a and best[a - c] + 1 < best[a]:
                best[a] = best[a - c] + 1

    return best[amount]


if __name__ == "__main__":
    us = [25, 10, 5, 1]

    # Test 1 — worked example: 67 cents
    assert coin_change(us, 67) == [25, 25, 10, 5, 1, 1]

    # Test 2 — practice and knowledge check
    assert coin_change(us, 91) == [25, 25, 25, 10, 5, 1]
    assert len(coin_change(us, 41)) == 4

    # Test 3 — greedy fails for {1, 3, 4}
    assert coin_change([4, 3, 1], 6) == [4, 1, 1]
    assert min_coins_dp([4, 3, 1], 6) == 2

    # Test 4 — US coins are canonical: greedy always matches DP
    for amount in range(1, 200):
        assert len(coin_change(us, amount)) == min_coins_dp(us, amount)

    # Test 5 — find every amount below 20 where greedy loses with {1, 3, 4}
    bad = [a for a in range(1, 20) if len(coin_change([1, 3, 4], a)) > min_coins_dp([1, 3, 4], a)]
    print("greedy loses for", bad)
    assert 6 in bad

    print("Challenge 1 passed!")
