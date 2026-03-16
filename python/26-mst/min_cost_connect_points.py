"""
Min Cost to Connect All Points
Difficulty: Medium

Problem: Given n points on a 2D plane, find the minimum cost to connect all points where cost = Manhattan distance. Each point can be connected via a path.

Example 1:
  Input:  points = [[0,0],[2,2],[3,10],[5,2],[7,0]]...
  Output: 20

Time: O(n² log n), Space: O(n)

"""

def min_cost_connect_points(s: str, t: str) -> Any:  # specify return type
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
        points = [[0, 0], [2, 2], [3, 10], [5, 2], [7, 0]]
        result = min_cost_connect_points(points)
        try:
            assert result == 20, f'Test 1: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        points = [[0, 0], [2, 2], [3, 10], [5, 2], [7, 0]]
        result = min_cost_connect_points(points)
        try:
            assert result == 20, f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")