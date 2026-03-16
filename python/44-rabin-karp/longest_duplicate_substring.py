"""
Longest Duplicate Substring
Difficulty: Hard

Problem: Find the longest substring that appears at least twice in s. Use rolling hash + binary search on length.

Example 1:
  Input:  s = "banana"...
  Output: "ana"

"""

def longest_duplicate_substring() -> Any:  # specify return type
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
        s = 'banana'
        result = longest_duplicate_substring(s)
        try:
            assert result == 'ana', f'Test 1: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        s = 'banana'
        result = longest_duplicate_substring(s)
        try:
            assert result == 'ana', f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")