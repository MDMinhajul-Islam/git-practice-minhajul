"""LeetCode 53 — Maximum Subarray
Source: https://leetcode.com/problems/maximum-subarray/
AI-assisted practice; not an official submission or claim of personal completion.

A best segment ending here either starts here or extends the best segment ending one position earlier. Track the greatest endpoint score seen so far; initialize from the first element so all-negative inputs remain correct. O(n) time, O(1) extra space.
Run: python leetcode-53-maximum-subarray.py --test
"""

def max_subarray(nums):
    ending = best = nums[0]
    for i in range(1, len(nums)):
        value = nums[i]
        ending = max(value, ending + value)
        best = max(best, ending)
    return best


def test():

    assert max_subarray([-8, -2, -6]) == -2
    assert max_subarray([5, -6, 8, 1, -4]) == 9
    assert max_subarray([0]) == 0
    from itertools import product
    for n in range(1, 7):
        for nums in product(range(-2, 3), repeat=n):
            oracle = max(sum(nums[i:j]) for i in range(n) for j in range(i+1, n+1))
            assert max_subarray(nums) == oracle


if __name__ == "__main__":
    import sys
    if "--test" in sys.argv:
        test()
        print("Tests passed")
