"""
First Bad Version
Difficulty: Easy

Problem: You have n versions [1..n]. Once a version is bad, all subsequent versions are bad. Given an API isBadVersion(version), find the first bad version using minimum calls.

Example 1:
  Input:  n = 5, bad = 4...
  Output: 4

Time: O(log n), Space: O(1)

"""

def first_bad_version() -> Any:  # specify return type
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
        n = 5
        bad = 4
        result = first_bad_version(n, bad)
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
        n = 5
        bad = 4
        result = first_bad_version(n, bad)
        try:
            assert result == 4, f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")