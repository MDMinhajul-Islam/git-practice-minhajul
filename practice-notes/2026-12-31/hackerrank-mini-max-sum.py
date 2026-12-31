"""AI-assisted practice solution (not an official judge submission).
Source: HackerRank | Mini-Max Sum
https://www.hackerrank.com/challenges/mini-max-sum/problem

Every four-element sum is the total minus one of the five values.
Exclude the largest value to minimize the result, or the smallest to maximize.
Time O(n), auxiliary space O(1) for n input values.
The HackerRank wrapper prints the two results without returning them.
Run self-tests with --test, or give five integers on standard input.
"""


def bounds(arr: list[int]) -> tuple[int, int]:
    total = sum(arr)
    return total - max(arr), total - min(arr)


def miniMaxSum(arr):
    print(*bounds(arr))


def _test():
    from itertools import combinations, product
    cases = 0
    for row in product(range(1, 5), repeat=5):
        candidates = [sum(group) for group in combinations(row, 4)]
        assert bounds(list(row)) == (min(candidates), max(candidates))
        cases += 1
    assert bounds([10**9] * 5) == (4 * 10**9, 4 * 10**9)
    assert bounds([2, 8, 2, 11, 6]) == (18, 27)
    print(f'PASS: {cases} exhaustive cases plus two boundary checks')


if __name__ == '__main__':
    import sys
    if '--test' in sys.argv:
        _test()
    else:
        miniMaxSum(list(map(int, sys.stdin.readline().split())))
