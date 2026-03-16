"""
Swim in Rising Water
Difficulty: Hard

Problem: In an n×n grid where grid[i][j] is the elevation, rain rises at time t. At time t you can swim to adjacent cells with elevation ≤ t. Find minimum time to swim from top-left to bottom-right.

Example 1:
  Input:  grid = [[0,2],[1,3]]...
  Output: 3

Time: O(mn log(mn)), Space: O(mn)

"""

def swim_in_rising_water() -> Any:  # specify return type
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
        grid = [[0, 2], [1, 3]]
        result = swim_in_rising_water(grid)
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
        grid = [[0, 2], [1, 3]]
        result = swim_in_rising_water(grid)
        try:
            assert result == 3, f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")