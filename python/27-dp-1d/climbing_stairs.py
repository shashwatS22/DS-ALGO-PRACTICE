"""
Climbing Stairs
Difficulty: Easy

Problem: You can climb 1 or 2 steps. How many distinct ways to climb to the top of n stairs?

Example 1:
  Input:  n = 5...
  Output: 8

Time: O(n), Space: O(1)

"""

def climbing_stairs() -> Any:  # specify return type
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
        result = climbing_stairs(n)
        try:
            assert result == 8, f'Test 1: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        n = 5
        result = climbing_stairs(n)
        try:
            assert result == 8, f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")