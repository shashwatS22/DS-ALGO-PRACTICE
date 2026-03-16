"""
Longest Substring Without Repeating Characters
Difficulty: Medium

Problem: Given a string, find the length of the longest substring without any repeating characters.

Example 1:
  Input:  s = "abcabcbb"...
  Output: 3

Example 2:
  Input:  s = "bbbbb"...
  Output: 1

Time: O(n), Space: O(charset)

Explanation: "abc" is the longest substring without repeating characters.

"""

def longest_substring_no_repeat() -> Any:  # specify return type
    pass


if __name__ == "__main__":
    import sys
    quick = "--full" not in sys.argv
    passed = 0
    tests_run = 0
    if quick and 1 > 2:
        pass  # skip in quick mode
    else:
        tests_run += 1
        s = 'abcabcbb'
        result = longest_substring_no_repeat(s)
        try:
            assert result == 3, f'Test 1: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 2:
        pass  # skip in quick mode
    else:
        tests_run += 1
        s = 'bbbbb'
        result = longest_substring_no_repeat(s)
        try:
            assert result == 1, f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 3 > 2:
        pass  # skip in quick mode
    else:
        tests_run += 1
        s = ''
        result = longest_substring_no_repeat(s)
        try:
            assert result == 0, f'Test 3: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 4 > 2:
        pass  # skip in quick mode
    else:
        tests_run += 1
        s = 'a'
        result = longest_substring_no_repeat(s)
        try:
            assert result == 1, f'Test 4: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 5 > 2:
        pass  # skip in quick mode
    else:
        tests_run += 1
        s = 'aa'
        result = longest_substring_no_repeat(s)
        try:
            assert result == 1, f'Test 5: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")