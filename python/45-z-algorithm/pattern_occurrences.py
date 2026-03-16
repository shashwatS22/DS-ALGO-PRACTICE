"""
Pattern Occurrences in Text
Difficulty: Medium

Problem: Find all starting indices where pattern appears in text using the Z-function. Return them in sorted order.

Example 1:
  Input:  text = "aabaabaabaab" pattern = "aab"...
  Output: [0, 3, 6, 9]

"""

def pattern_occurrences() -> Any:  # specify return type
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
        text = 'aabaabaabaab'
        pattern = 'aab'
        result = pattern_occurrences(text, pattern)
        try:
            assert result == [0, 3, 6, 9], f'Test 1: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        text = 'aabaabaabaab'
        pattern = 'aab'
        result = pattern_occurrences(text, pattern)
        try:
            assert result == [0, 3, 6, 9], f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")