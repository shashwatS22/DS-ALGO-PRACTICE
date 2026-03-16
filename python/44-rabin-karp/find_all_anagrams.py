"""
Find All Anagrams in a String
Difficulty: Medium

Problem: Return all start indices of anagrams of pattern p in string s.

Example 1:
  Input:  s = "cbaebabacd" p = "abc"...
  Output: [0, 6]

Time: O(n), Space: O(1)

"""

def find_all_anagrams() -> Any:  # specify return type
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
        s = 'cbaebabacd'
        p = 'abc'
        result = find_all_anagrams(s, p)
        try:
            assert result == [0, 6], f'Test 1: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        s = 'cbaebabacd'
        p = 'abc'
        result = find_all_anagrams(s, p)
        try:
            assert result == [0, 6], f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")