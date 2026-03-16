"""
Permutation in String
Difficulty: Medium

Problem: Given strings s1 and s2, return true if s2 contains a permutation of s1 as a substring.

Example 1:
  Input:  s1 = "ab" s2 = "eidbaooo"...
  Output: true

Time: O(n), Space: O(charset)

Explanation: s2 contains "ba" which is a permutation of "ab".

"""

def permutation_in_string(s: str, t: str) -> Any:  # specify return type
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
        s1 = 'ab'
        s2 = 'eidbaooo'
        result = permutation_in_string(s1, s2)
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
        s1 = 'a'
        s2 = 'a'
        result = permutation_in_string(s1, s2)
        try:
            assert result == True, f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 3 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        s1 = 'ab'
        s2 = 'a'
        result = permutation_in_string(s1, s2)
        try:
            assert result == False, f'Test 3: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")