"""
Shortest Path in Binary Matrix
Difficulty: Medium

Problem: In an n×n binary matrix, find the length of the shortest clear path (only 0s) from top-left to bottom-right. Return -1 if no such path. 8-directional movement.

Example 1:
  Input:  grid = [[0,1],[1,0]]...
  Output: 2

Example 2:
  Input:  grid = [[0,0,0],[1,1,0],[1,1,0]]...
  Output: 4

Time: O(mn), Space: O(mn)

"""

def shortest_path_binary_matrix() -> Any:  # specify return type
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
        grid = [[0, 1], [1, 0]]
        result = shortest_path_binary_matrix(grid)
        try:
            assert result == 2, f'Test 1: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 2:
        pass  # skip in quick mode
    else:
        tests_run += 1
        grid = [[0, 0, 0], [1, 1, 0], [1, 1, 0]]
        result = shortest_path_binary_matrix(grid)
        try:
            assert result == 4, f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 3 > 2:
        pass  # skip in quick mode
    else:
        tests_run += 1
        grid = [[0, 1], [1, 0]]
        result = shortest_path_binary_matrix(grid)
        try:
            assert result == 2, f'Test 3: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 4 > 2:
        pass  # skip in quick mode
    else:
        tests_run += 1
        grid = [[0, 0, 0], [1, 1, 0], [1, 1, 0]]
        result = shortest_path_binary_matrix(grid)
        try:
            assert result == 4, f'Test 4: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")