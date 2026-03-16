"""
Interleaving String
Difficulty: Hard

Problem: Given strings s1, s2, s3, return true if s3 is formed by interleaving s1 and s2.

Example 1:
  Input:  s1 = "aabcc", s2 = "dbbca", s3 = "aadbbcbcac"...
  Output: true

"""

def interleaving_string(s: str, t: str) -> Any:  # specify return type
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
        s1 = 'aabcc'
        s2 = 'dbbca'
        s3 = 'aadbbcbcac'
        result = interleaving_string(s1, s2, s3)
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
        s1 = 'aabcc'
        s2 = 'dbbca'
        s3 = 'aadbbcbcac'
        result = interleaving_string(s1, s2, s3)
        try:
            assert result == True, f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")