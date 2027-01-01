"""CSES 1070 — Permutations
Source: https://cses.fi/problemset/task/1070/
AI-assisted practice; not an official submission or claim of personal completion.

List evens before odds in ascending order. Within either group the gap is two; for n >= 4, the boundary from the largest even to one is at least three. Two and three cannot be arranged; one is trivial. O(n) time and O(n) returned output space.
Run: python cses-1070-permutations.py --test
"""

def beautiful(n):
    if n in (2, 3):
        return None
    return list(range(2, n+1, 2)) + list(range(1, n+1, 2))


def solve(n):
    result = beautiful(n)
    return "NO SOLUTION" if result is None else " ".join(map(str, result))


def test():

    assert solve(2) == "NO SOLUTION"
    assert solve(3) == "NO SOLUTION"
    assert solve(1) == "1"
    from itertools import permutations
    for n in (2, 3):
        assert not any(all(abs(a-b)>1 for a,b in zip(p,p[1:])) for p in permutations(range(1,n+1)))
    for n in range(4, 101):
        p = beautiful(n)
        assert sorted(p) == list(range(1, n+1))
        assert all(abs(a-b)>1 for a,b in zip(p,p[1:]))


if __name__ == "__main__":
    import sys
    if "--test" in sys.argv:
        test()
        print("Tests passed")
