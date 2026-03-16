"""
Falling Squares
Difficulty: Hard

Problem: Squares fall onto an infinite X-axis. After each drop, return the height of the tallest stack.

Example 1:
  Input:  positions = [[1,2],[2,3],[6,1]]...
  Output: [2, 5, 5]

"""

def falling_squares(s: str, t: str) -> Any:  # specify return type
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
        positions = [[1, 2], [2, 3], [6, 1]]
        result = falling_squares(positions)
        try:
            assert result == [2, 5, 5], f'Test 1: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        positions = [[1, 2], [2, 3], [6, 1]]
        result = falling_squares(positions)
        try:
            assert result == [2, 5, 5], f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")