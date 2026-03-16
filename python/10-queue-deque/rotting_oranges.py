"""
Rotting Oranges
Difficulty: Medium

Problem: In a grid, 0=empty, 1=fresh, 2=rotten. Every minute, rotten oranges make adjacent fresh ones rotten. Return minutes until no fresh oranges remain, or -1 if impossible.

Example 1:
  Input:  grid = [[2,1,1],[1,1,0],[0,1,1]]...
  Output: 4

Example 2:
  Input:  grid = [[2,1,1],[0,1,1],[1,0,1]]...
  Output: -1

Time: O(mn), Space: O(mn)

"""

def rotting_oranges() -> Any:  # specify return type
    pass


if __name__ == "__main__":
    import sys
    quick = "--full" not in sys.argv
    passed = 0
    tests_run = 0
    if quick and 1 > 2:
        pass  # skip in quick mode
    else:
        tests_run += 1
        grid = [[2, 1, 1], [1, 1, 0], [0, 1, 1]]
        result = rotting_oranges(grid)
        try:
            assert result == 4, f'Test 1: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 2:
        pass  # skip in quick mode
    else:
        tests_run += 1
        grid = [[2, 1, 1], [0, 1, 1], [1, 0, 1]]
        result = rotting_oranges(grid)
        try:
            assert result == -1, f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 3 > 2:
        pass  # skip in quick mode
    else:
        tests_run += 1
        grid = [[2, 1, 1], [1, 1, 0], [0, 1, 1]]
        result = rotting_oranges(grid)
        try:
            assert result == 4, f'Test 3: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 4 > 2:
        pass  # skip in quick mode
    else:
        tests_run += 1
        grid = [[2, 1, 1], [0, 1, 1], [1, 0, 1]]
        result = rotting_oranges(grid)
        try:
            assert result == -1, f'Test 4: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")