"""CSES 1069 — Repetitions
Source: https://cses.fi/problemset/task/1069/
AI-assisted practice; not an official submission or claim of personal completion.

Keep the size of the current same-character run and the maximum size seen so far. A changed character resets the current run to one. O(n) time and O(1) extra space.
Run: python cses-1069-repetitions.py --test
"""

def longest_run(text):
    previous = None
    run = best = 0
    for char in text:
        run = run + 1 if char == previous else 1
        best = max(best, run)
        previous = char
    return best


def test():

    assert longest_run("CCATTTTG") == 4
    assert longest_run("G") == 1
    assert longest_run("ACGT") == 1
    from itertools import groupby, product
    for n in range(1, 8):
        for letters in product("AC", repeat=n):
            assert longest_run(letters) == max(len(list(g)) for _, g in groupby(letters))


if __name__ == "__main__":
    import sys
    if "--test" in sys.argv:
        test()
        print("Tests passed")
