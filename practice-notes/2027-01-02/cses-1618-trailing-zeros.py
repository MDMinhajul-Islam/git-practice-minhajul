"""CSES 1618 — Trailing Zeros
Source: https://cses.fi/problemset/task/1618/
AI-assisted practice; not an official submission or claim of personal completion.

A trailing decimal zero uses one factor of five and one of two. Factorials have more twos, so count fives by repeatedly dividing by five, including extra factors from multiples of higher powers. O(log n) time, O(1) space.
Run tests: python cses-1618-trailing-zeros.py --test
"""

def trailing_zeros(n):
    total=0
    while n>=5:
        n//=5
        total+=n
    return total


def test():

    assert trailing_zeros(4)==0
    assert trailing_zeros(25)==6
    assert trailing_zeros(1000)==249
    from math import factorial
    for n in range(200):
        s=str(factorial(n))
        assert trailing_zeros(n)==len(s)-len(s.rstrip("0"))


if __name__ == "__main__":
    import sys
    if "--test" in sys.argv:
        test()
        print("Tests passed")
    else:
        print(trailing_zeros(int(sys.stdin.readline())))
