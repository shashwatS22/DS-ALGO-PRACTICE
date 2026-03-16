"""
Repeated Substring Pattern
Difficulty: Easy

Problem: Return true if the string can be constructed by repeating a substring of it.

Example 1:
  Input:  s = "abcabcabcabc"...
  Output: true

Explanation: "abc" repeated 4 times.

"""

def repeated_substring_pattern(s: str, t: str) -> Any:  # specify return type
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
        s = 'abcabcabcabc'
        result = repeated_substring_pattern(s)
        try:
            assert result == True, f'Test 1: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        s = 'abcabcabcabc'
        result = repeated_substring_pattern(s)
        try:
            assert result == True, f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")