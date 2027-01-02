"""LeetCode 49 — Group Anagrams
Source: https://leetcode.com/problems/group-anagrams/
AI-assisted practice; not an official submission or claim of personal completion.

A 26-counter tuple is a canonical key for lowercase English letter multiplicities. Words with identical keys belong together. O(total characters + 26n) expected time, O(26n) worst-case keys plus output references.
Run tests: python leetcode-49-group-anagrams.py --test
"""

def group_anagrams(words):
    groups={}
    for word in words:
        counts=[0]*26
        for c in word:
            counts[ord(c)-ord("a")]+=1
        groups.setdefault(tuple(counts),[]).append(word)
    return list(groups.values())


def test():

    def canonical(groups):
        return sorted(sorted(group) for group in groups)
    assert canonical(group_anagrams(["","ab","ba","bb","ab"])) == [[""],["ab","ab","ba"],["bb"]]
    from itertools import product
    from random import Random
    rng=Random(5)
    words=["".join(p) for n in range(4) for p in product("abc",repeat=n)]
    for _ in range(100):
        batch=rng.choices(words,k=12)
        oracle={}
        for word in batch:
            oracle.setdefault("".join(sorted(word)),[]).append(word)
        assert canonical(group_anagrams(batch))==canonical(oracle.values())


if __name__ == "__main__":
    import sys
    if "--test" in sys.argv:
        test()
        print("Tests passed")
