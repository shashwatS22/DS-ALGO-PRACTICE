"""
Find First Occurrence in String
Difficulty: Easy

Problem: Return the index of the first occurrence of needle in haystack, or -1 if absent. Solve in O(n+m).

Example 1:
  Input:  haystack = "sadbutsad" needle = "sad"...
  Output: 0

Time: O(n+m), Space: O(m)

"""

def str_str(s: str, t: str) -> Any:  # specify return type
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
        haystack = 'sadbutsad'
        needle = 'sad'
        result = str_str(haystack, needle)
        try:
            assert result == 0, f'Test 1: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        haystack = 'sadbutsad'
        needle = 'sad'
        result = str_str(haystack, needle)
        try:
            assert result == 0, f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")