"""
Minimum Window Substring
Difficulty: Hard

Problem: Given strings s and t, return the minimum window in s that contains all characters of t. Return "" if no such window exists.

Example 1:
  Input:  s = "ADOBECODEBANC" t = "ABC"...
  Output: "BANC"

Time: O(n), Space: O(charset)

"""

def minimum_window_substring(s: str, t: str) -> Any:  # specify return type
    pass


if __name__ == "__main__":
    import sys
    quick = "--full" not in sys.argv
    passed = 0
    tests_run = 0
    if quick and 1 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        s = 'ADOBECODEBANC'
        t = 'ABC'
        result = minimum_window_substring(s, t)
        try:
            assert result == 'BANC', f'Test 1: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        s = 'ADOBECODEBANC'
        t = 'ABC'
        result = minimum_window_substring(s, t)
        try:
            assert result == 'BANC', f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")