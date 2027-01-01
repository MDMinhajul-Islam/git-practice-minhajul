"""HackerRank — Apple and Orange
Source: https://www.hackerrank.com/challenges/apple-and-orange/problem
AI-assisted practice; not an official submission or claim of personal completion.

Translate each signed displacement by the tree coordinate, then count endpoints within the closed interval. No positions need to be stored. O(m+n) time and O(1) additional space.
Run: python hackerrank-apple-and-orange.py --test
"""

def count_fruit(s, t, a, b, apples, oranges):
    def count(tree, distances):
        return sum(s <= tree + d <= t for d in distances)
    return count(a, apples), count(b, oranges)


def print_counts(s, t, a, b, apples, oranges):
    print(*count_fruit(s, t, a, b, apples, oranges), sep="\n")


def test():

    assert count_fruit(10,14,8,20,[2,6,1,7],[-10,-6,-5]) == (2,2)
    assert count_fruit(10,10,8,20,[2,3],[-10]) == (1,1)
    assert count_fruit(5,9,1,15,[],[]) == (0,0)
    from random import Random
    rng = Random(23)
    for _ in range(100):
        aa = [rng.randint(-12,12) for _ in range(15)]
        bb = [rng.randint(-12,12) for _ in range(17)]
        expected = (len([x for x in aa if x+1 in range(5,10)]),
                    len([x for x in bb if x+15 in range(5,10)]))
        assert count_fruit(5,9,1,15,aa,bb) == expected


if __name__ == "__main__":
    import sys
    if "--test" in sys.argv:
        test()
        print("Tests passed")
