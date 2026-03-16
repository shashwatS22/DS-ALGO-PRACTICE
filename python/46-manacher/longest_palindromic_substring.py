"""
Longest Palindromic Substring
Difficulty: Medium

Problem: Return the longest palindromic substring. Solve in O(n) using Manacher's.

Example 1:
  Input:  s = "babad"...
  Output: "bab"  (or "aba")

Time: O(n), Space: O(n)

"""

def longest_palindromic_substring() -> Any:  # specify return type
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
        s = 'babad'
        result = longest_palindromic_substring(s)
        try:
            assert result == '"bab"  (or "aba")', f'Test 1: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        s = 'babad'
        result = longest_palindromic_substring(s)
        try:
            assert result == '"bab"  (or "aba")', f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")