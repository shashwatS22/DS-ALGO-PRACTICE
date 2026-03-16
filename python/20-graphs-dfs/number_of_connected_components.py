"""
Number of Connected Components
Difficulty: Medium

Problem: Given n nodes and edges in an undirected graph, return the number of connected components.

Example 1:
  Input:  n = 5 edges = [[0,1],[1,2],[3,4]]...
  Output: 2

Time: O(V+E), Space: O(V)

"""

def number_of_connected_components() -> Any:  # specify return type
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
        edges = [[0, 1], [1, 2], [3, 4]]
        result = number_of_connected_components(n, edges)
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
        n = 5
        edges = [[0, 1], [1, 2], [3, 4]]
        result = number_of_connected_components(n, edges)
        try:
            assert result == 2, f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")