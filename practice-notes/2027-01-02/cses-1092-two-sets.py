"""CSES 1092 — Two Sets
Source: https://cses.fi/problemset/task/1092/
AI-assisted practice; not an official submission or claim of personal completion.

The total must be even. For n divisible by four, each block of four splits its endpoints versus its middle pair. For n congruent to three, start with {1,2} and {3}, then split the remaining blocks. O(n) time, O(n) output.
Run tests: python cses-1092-two-sets.py --test
"""

def partition(n):
    if n%4 not in (0,3):
        return None
    a,b=([1,2],[3]) if n%4==3 else ([],[])
    start=4 if n%4==3 else 1
    for k in range(start,n+1,4):
        a.extend((k,k+3))
        b.extend((k+1,k+2))
    return a,b

def format_partition(n):
    parts=partition(n)
    if parts is None:
        return "NO"
    return "\n".join(["YES"]+[line for p in parts for line in (str(len(p))," ".join(map(str,p)))])


def test():

    assert partition(2) is None
    assert partition(3)==([1,2],[3])
    for n in range(1,1001):
        result=partition(n)
        assert (result is not None)==(n*(n+1)//2%2==0)
        if result:
            a,b=result
            assert sorted(a+b)==list(range(1,n+1))
            assert sum(a)==sum(b)


if __name__ == "__main__":
    import sys
    if "--test" in sys.argv:
        test()
        print("Tests passed")
    else:
        print(format_partition(int(sys.stdin.readline())))
