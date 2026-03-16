"""
Minimum Cost to Reach City (Negative Weights)
Difficulty: Hard

Problem: Given a directed graph with possible negative edge weights and a source, find shortest distances to all nodes. Detect if a negative cycle exists.

Example 1:
  Input:  n=5, edges=[[0,1,-1],[0,2,4],[1,2,3],[1,3,2],[1,4,2],[3,2,5],[3,1,1],[4,3,-3]] s...
  Output: dist = [0, -1, 2, -2, 1]

"""

def min_cost_city_negative_weights(s: str, t: str) -> Any:  # specify return type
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
        edges = [[0, 1, -1], [0, 2, 4], [1, 2, 3], [1, 3, 2], [1, 4, 2], [3, 2, 5], [3, 1, 1], [4, 3, -3]]
        src = 0
        result = min_cost_city_negative_weights(n, edges, src)
        try:
            assert result == 'dist = [0, -1, 2, -2, 1]', f'Test 1: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        n = 5
        edges = [[0, 1, -1], [0, 2, 4], [1, 2, 3], [1, 3, 2], [1, 4, 2], [3, 2, 5], [3, 1, 1], [4, 3, -3]]
        src = 0
        result = min_cost_city_negative_weights(n, edges, src)
        try:
            assert result == 'dist = [0, -1, 2, -2, 1]', f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")