"""
All Pairs Shortest Path with Negative Edges
Difficulty: Hard

Problem: Given a weighted directed graph (may have negative weights, no negative cycles), compute the shortest path between every pair of nodes.

Example 1:
  Input:  n=4 edges=[[0,1,3],[0,3,7],[1,2,2],[2,3,1],[3,0,6],[3,1,1]]...
  Output: dist[0][2] = 5  (0→1→2) dist[3][2] = 3  (3→1→2) (full 4×4 matrix)

"""

def all_pairs_shortest_path_negative(s: str, t: str) -> Any:  # specify return type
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
        n = 4
        edges = [[0, 1, 3], [0, 3, 7], [1, 2, 2], [2, 3, 1], [3, 0, 6], [3, 1, 1]]
        result = all_pairs_shortest_path_negative(n, edges)
        try:
            assert result == 'dist[0][2] = 5  (0→1→2)\ndist[3][2] = 3  (3→1→2)\n(full 4×4 matrix)', f'Test 1: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        n = 4
        edges = [[0, 1, 3], [0, 3, 7], [1, 2, 2], [2, 3, 1], [3, 0, 6], [3, 1, 1]]
        result = all_pairs_shortest_path_negative(n, edges)
        try:
            assert result == 'dist[0][2] = 5  (0→1→2)\ndist[3][2] = 3  (3→1→2)\n(full 4×4 matrix)', f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")