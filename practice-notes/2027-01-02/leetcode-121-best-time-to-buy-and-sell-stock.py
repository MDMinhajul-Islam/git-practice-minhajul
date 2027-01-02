"""LeetCode 121 — Best Time to Buy and Sell Stock
Source: https://leetcode.com/problems/best-time-to-buy-and-sell-stock/
AI-assisted practice; not an official submission or claim of personal completion.

Keep the cheapest earlier price and compare each later price against it. A zero baseline allows no trade when prices fall. O(n) time, O(1) space.
Run tests: python leetcode-121-best-time-to-buy-and-sell-stock.py --test
"""

def max_profit(prices):
    low = None
    best = 0
    for p in prices:
        if low is not None:
            best = max(best, p-low)
        low = p if low is None else min(low,p)
    return best


def test():

    assert max_profit([9, 3, 6, 2, 8]) == 6
    assert max_profit([6,5,1]) == 0
    assert max_profit([4]) == 0
    from itertools import product
    for n in range(1,6):
        for p in product(range(4),repeat=n):
            assert max_profit(p) == max([0]+[p[j]-p[i] for i in range(n) for j in range(i+1,n)])


if __name__ == "__main__":
    import sys
    if "--test" in sys.argv:
        test()
        print("Tests passed")
