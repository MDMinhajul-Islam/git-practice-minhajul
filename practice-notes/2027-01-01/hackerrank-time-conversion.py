"""HackerRank — Time Conversion
Source: https://www.hackerrank.com/challenges/time-conversion/problem
AI-assisted practice; not an official submission or claim of personal completion.

Convert the hour to a zero-based half-day using modulo twelve, add twelve for PM, and retain minutes and seconds unchanged. Fixed-size input means O(1) time and space.
Run: python hackerrank-time-conversion.py --test
"""

def convert(clock):
    hour = int(clock[:2]) % 12
    if clock[-2:] == "PM":
        hour += 12
    return f"{hour:02d}" + clock[2:8]


def test():

    assert convert("12:34:56AM") == "00:34:56"
    assert convert("12:34:56PM") == "12:34:56"
    assert convert("09:08:07PM") == "21:08:07"
    from datetime import datetime
    for hour in range(24):
        for minute in (0, 19, 59):
            time = datetime(2001, 1, 1, hour, minute, 37)
            assert convert(time.strftime("%I:%M:%S%p")) == time.strftime("%H:%M:%S")


if __name__ == "__main__":
    import sys
    if "--test" in sys.argv:
        test()
        print("Tests passed")
