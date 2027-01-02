"""CSES 1633 — Dice Combinations
Source: https://cses.fi/problemset/task/1633/
AI-assisted practice; not an official submission or claim of personal completion.

Every ordering for a target sum ends with one of six possible last faces. Keep the last six dynamic-programming counts in a deque and maintain their running sum. O(n) time, O(1) extra space under the fixed six-face rule.
Run tests: python cses-1633-dice-combinations.py --test
"""

from collections import deque
MOD=10**9+7

def count_ways(n):
    window=deque([1])
    rolling=1
    current=1
    for _ in range(n):
        current=rolling
        window.append(current)
        rolling=(rolling+current)%MOD
        if len(window)>6:
            rolling=(rolling-window.popleft())%MOD
    return current


def test():

    assert count_ways(1)==1
    assert count_ways(6)==32
    assert count_ways(7)==63
    dp=[1]
    for n in range(1,501):
        dp.append(sum(dp[max(0,n-6):n])%MOD)
        assert count_ways(n)==dp[n]
    assert 0<=count_ways(10**6)<MOD


if __name__ == "__main__":
    import sys
    if "--test" in sys.argv:
        test()
        print("Tests passed")
    else:
        print(count_ways(int(sys.stdin.readline())))
