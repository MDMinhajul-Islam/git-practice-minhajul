"""Codeforces 71A — Way Too Long Words
Source: https://codeforces.com/problemset/problem/71/A
AI-assisted practice; not an official submission or claim of personal completion.

Retain short words. For a longer word, its endpoints plus its interior character count suffice for the required abbreviation. O(n) time and O(n) output over total input length; length access itself is constant in Python.
Run tests: python codeforces-71a-way-too-long-words.py --test
"""

def abbreviate(word):
    return word if len(word)<=10 else f"{word[0]}{len(word)-2}{word[-1]}"


def test():

    assert abbreviate("abcdefghij")=="abcdefghij"
    assert abbreviate("abcdefghijk")=="a9k"
    assert abbreviate("x"*100)=="x98x"
    for n in range(1,101):
        s="a"+"b"*(n-2)+"z" if n>=2 else "a"
        result=abbreviate(s)
        if n<=10:
            assert result==s
        else:
            assert result[0]==s[0] and result[-1]==s[-1] and int(result[1:-1])==n-2


if __name__ == "__main__":
    import sys
    if "--test" in sys.argv:
        test()
        print("Tests passed")
    else:
        count=int(sys.stdin.readline())
        for _ in range(count):
            print(abbreviate(sys.stdin.readline().strip()))
