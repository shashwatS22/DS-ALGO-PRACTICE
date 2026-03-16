"""
Longest Repeating Character Replacement
Difficulty: Medium

Problem: Given a string and integer k, you can replace at most k characters. Return the length of the longest substring containing the same letter after replacements.

Example 1:
  Input:  s = "AABABBA" k = 1...
  Output: 4

Time: O(n), Space: O(1)

Explanation: Replace the one 'B' in "AABA" or "ABBA" to get "AAAA" or "BBBB" of length 4.

"""

def longest_repeating_character_replacement() -> Any:  # specify return type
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
        s = 'AABABBA'
        k = 1
        result = longest_repeating_character_replacement(s, k)
        try:
            assert result == 4, f'Test 1: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        s = 'A'
        k = 0
        result = longest_repeating_character_replacement(s, k)
        try:
            assert result == 1, f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 3 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        s = 'AB'
        k = 1
        result = longest_repeating_character_replacement(s, k)
        try:
            assert result == 2, f'Test 3: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")