"""
Path With Minimum Effort
Difficulty: Medium

Problem: In a 2D grid of heights, find a path from top-left to bottom-right minimizing the maximum absolute difference in heights between consecutive cells.

Example 1:
  Input:  heights = [[1,2,2],[3,8,2],[5,3,5]]...
  Output: 2

Time: O(mn log(mn)), Space: O(mn)

Explanation: Path 1→3→5→3→5, max difference = 2.

"""

def path_with_minimum_effort(s: str, t: str) -> Any:  # specify return type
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
        heights = [[1, 2, 2], [3, 8, 2], [5, 3, 5]]
        result = path_with_minimum_effort(heights)
        try:
            assert result == 2, f'Test 1: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        heights = [[1, 2, 2], [3, 8, 2], [5, 3, 5]]
        result = path_with_minimum_effort(heights)
        try:
            assert result == 2, f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")