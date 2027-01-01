"""LeetCode 242 — Valid Anagram
Source: https://leetcode.com/problems/valid-anagram/
AI-assisted practice; not an official submission or claim of personal completion.

Count characters in the first word; subtract occurrences in the second. Reject missing character counts immediately and require equal lengths. Dictionary keys support Unicode as well. O(n) expected time, O(k) space for k distinct characters.
Run: python leetcode-242-valid-anagram.py --test
"""

def is_anagram(s, t):
    if len(s) != len(t):
        return False
    counts = {}
    for char in s:
        counts[char] = counts.get(char, 0) + 1
    for char in t:
        if not counts.get(char):
            return False
        counts[char] -= 1
    return True


def test():

    assert is_anagram("silent", "listen")
    assert not is_anagram("aab", "abb")
    assert is_anagram("éব", "বé")
    from itertools import product
    words = ["".join(p) for n in range(4) for p in product("abc", repeat=n)]
    for a in words:
        for b in words:
            assert is_anagram(a, b) == (sorted(a) == sorted(b))


if __name__ == "__main__":
    import sys
    if "--test" in sys.argv:
        test()
        print("Tests passed")
