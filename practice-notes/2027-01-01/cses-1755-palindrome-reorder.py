"""CSES 1755 — Palindrome Reorder
Source: https://cses.fi/problemset/task/1755/
AI-assisted practice; not an official submission or claim of personal completion.

Every noncentral position must have a matching character on the opposite side. At most one count can be odd. Construct the left half from pairs, place the odd leftover in the middle, then reflect the half. O(n) time for fixed alphabet, O(n) result storage and O(26) counts.
Run: python cses-1755-palindrome-reorder.py --test
"""

from collections import Counter


def reorder(text):
    counts = Counter(text)
    odd = [c for c, amount in counts.items() if amount % 2]
    if len(odd) > 1:
        return None
    half = "".join(c*(counts[c]//2) for c in sorted(counts))
    return half + (odd[0] if odd else "") + half[::-1]


def solve(text):
    result = reorder(text)
    return "NO SOLUTION" if result is None else result


def test():

    assert solve("ABCD") == "NO SOLUTION"
    assert solve("BBBAA") == "ABBBA"
    assert solve("Z") == "Z"
    from itertools import product
    for n in range(1, 8):
        for chars in product("ABC", repeat=n):
            s = "".join(chars)
            p = reorder(s)
            assert (p is not None) == (sum(v%2 for v in Counter(s).values()) <= 1)
            if p is not None:
                assert p == p[::-1] and Counter(p) == Counter(s)


if __name__ == "__main__":
    import sys
    if "--test" in sys.argv:
        test()
        print("Tests passed")
