"""
Is Graph Bipartite?
Difficulty: Medium

Problem: Given an undirected graph, return true if it can be colored with 2 colors such that no two adjacent nodes share the same color.

Example 1:
  Input:  graph = [[1,2,3],[0,2],[0,1,3],[0,2]]...
  Output: false

Time: O(V+E), Space: O(V)

"""

def is_bipartite() -> Any:  # specify return type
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
        graph = [[1, 2, 3], [0, 2], [0, 1, 3], [0, 2]]
        result = is_bipartite(graph)
        try:
            assert result == False, f'Test 1: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        graph = [[1, 2, 3], [0, 2], [0, 1, 3], [0, 2]]
        result = is_bipartite(graph)
        try:
            assert result == False, f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")