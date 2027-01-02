"""Codeforces 231A — Team
Source: https://codeforces.com/problemset/problem/231/A
AI-assisted practice; not an official submission or claim of personal completion.

Each row is a three-member binary vote. A sum of at least two implies a majority. Count qualifying rows without storing a second collection. O(n) time, O(1) auxiliary space.
Run tests: python codeforces-231a-team.py --test
"""

def count_majority(votes):
    return sum(sum(row)>=2 for row in votes)


def test():

    assert count_majority([(0,0,0),(1,0,1),(0,1,0)])==1
    assert count_majority([])==0
    from itertools import product
    rows=list(product((0,1),repeat=3))
    assert count_majority(rows)==4
    for a,b,c in rows:
        assert count_majority([(a,b,c)])==int(bool(a and b or b and c or a and c))


if __name__ == "__main__":
    import sys
    if "--test" in sys.argv:
        test()
        print("Tests passed")
    else:
        n=int(sys.stdin.readline())
        print(count_majority(tuple(map(int,sys.stdin.readline().split())) for _ in range(n)))
