"""
Minimum Path Sum
Difficulty: Medium

Problem: Given an m×n grid of non-negative integers, find the path from top-left to bottom-right that minimizes the sum.

Example 1:
  Input:  grid = [[1,3,1],[1,5,1],[4,2,1]]...
  Output: 7

Time: O(mn), Space: O(mn)

Explanation: Path 1→3→1→1→1.

"""

def minimum_path_sum() -> Any:  # specify return type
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
        grid = [[1, 3, 1], [1, 5, 1], [4, 2, 1]]
        result = minimum_path_sum(grid)
        try:
            assert result == 7, f'Test 1: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        grid = [[1, 3, 1], [1, 5, 1], [4, 2, 1]]
        result = minimum_path_sum(grid)
        try:
            assert result == 7, f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")