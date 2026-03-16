"""
Longest Common Subsequence
Difficulty: Medium

Problem: Return the length of the longest subsequence common to both strings.

Example 1:
  Input:  text1 = "abcde" text2 = "ace"...
  Output: 3

Time: O(mn), Space: O(mn)

Explanation: LCS is "ace".

"""

def longest_common_subsequence() -> Any:  # specify return type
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
        text1 = 'abcde'
        text2 = 'ace'
        result = longest_common_subsequence(text1, text2)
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
        text1 = 'abcde'
        text2 = 'ace'
        result = longest_common_subsequence(text1, text2)
        try:
            assert result == 3, f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")