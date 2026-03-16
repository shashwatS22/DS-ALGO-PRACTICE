"""
Repeated String Match
Difficulty: Medium

Problem: Return the minimum number of times you must repeat string a so that string b is a substring. Return -1 if impossible.

Example 1:
  Input:  a = "abcd" b = "cdabcdab"...
  Output: 3

"""

def repeated_string_match() -> Any:  # specify return type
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
        a = 'abcd'
        b = 'cdabcdab'
        result = repeated_string_match(a, b)
        try:
            assert result == 3, f'Test 1: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        a = 'abcd'
        b = 'cdabcdab'
        result = repeated_string_match(a, b)
        try:
            assert result == 3, f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")