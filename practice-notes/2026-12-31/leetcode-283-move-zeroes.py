"""AI-assisted practice solution (not an official judge submission).
Source: LeetCode 283 | Move Zeroes
https://leetcode.com/problems/move-zeroes/

Keep a write cursor at the first unfilled nonzero slot. Move each nonzero
to that slot by swapping when necessary; the processed prefix stays stable.
The skipped positions are zeros, so swapping preserves all values.
Time O(n), auxiliary space O(1); no new array is allocated by the solution.
Run: python leetcode-283-move-zeroes.py
"""

class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        write = 0
        for read, value in enumerate(nums):
            if value != 0:
                if read != write:
                    nums[write], nums[read] = nums[read], nums[write]
                write += 1


if __name__ == '__main__':
    from itertools import product

    solve = Solution().moveZeroes
    for raw, expected in [([0, -8, 0, 3, 3], [-8, 3, 3, 0, 0]),
                          ([0, 0], [0, 0]), ([4, 7], [4, 7])]:
        assert solve(raw) is None
        assert raw == expected
    cases = 0
    for length in range(8):
        for values in product((-1, 0, 1), repeat=length):
            arr = list(values)
            keep = [v for v in values if v != 0]
            expected = keep + [0] * (len(values) - len(keep))
            assert solve(arr) is None and arr == expected, values
            cases += 1
    print(f'PASS: {cases} exhaustive cases plus three targeted checks')
