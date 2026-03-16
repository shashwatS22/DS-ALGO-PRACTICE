"""
Palindromic Substrings (Count All)
Difficulty: Medium

Problem: Count how many palindromic substrings are in s.

Example 1:
  Input:  s = "aaa"...
  Output: 6

Time: O(n²), Space: O(1)

Explanation: "a","a","a","aa","aa","aaa".

"""

def palindromic_substrings() -> Any:  # specify return type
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
        s = 'aaa'
        result = palindromic_substrings(s)
        try:
            assert result == 6, f'Test 1: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        s = 'aaa'
        result = palindromic_substrings(s)
        try:
            assert result == 6, f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")