"""HackerRank — Diagonal Difference
Source: https://www.hackerrank.com/challenges/diagonal-difference/problem
AI-assisted practice; not an official submission or claim of personal completion.

At row i the diagonal columns are i and n-1-i. Accumulate their signed difference per row, taking its magnitude only once. O(n) time and O(1) extra space, given an already loaded n-by-n matrix.
Run: python hackerrank-diagonal-difference.py --test
"""

def diagonal_difference(matrix):
    n = len(matrix)
    delta = 0
    for i, row in enumerate(matrix):
        delta += row[i] - row[n-1-i]
    return abs(delta)


def test():

    assert diagonal_difference([[8,1],[3,2]]) == 6
    assert diagonal_difference([[-15]]) == 0
    assert diagonal_difference([[2,0,7],[0,-8,0],[1,0,3]]) == 3
    from random import Random
    rng = Random(19)
    for n in range(1, 12):
        for _ in range(30):
            m = [[rng.randint(-30,30) for _ in range(n)] for _ in range(n)]
            d1 = sum(m[i][i] for i in range(n))
            d2 = sum(row[i] for i,row in enumerate(reversed(m)))
            assert diagonal_difference(m) == abs(d1-d2)


if __name__ == "__main__":
    import sys
    if "--test" in sys.argv:
        test()
        print("Tests passed")
