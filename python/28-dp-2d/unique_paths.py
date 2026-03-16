"""
Unique Paths
Difficulty: Medium

Problem: A robot starts at top-left of an m×n grid and can only move right or down. How many unique paths to bottom-right?

Example 1:
  Input:  m = 3, n = 7...
  Output: 28

Time: O(mn), Space: O(mn)

"""

def unique_paths() -> Any:  # specify return type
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
        m = 3
        n = 7
        result = unique_paths(m, n)
        try:
            assert result == 28, f'Test 1: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        m = 3
        n = 7
        result = unique_paths(m, n)
        try:
            assert result == 28, f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")