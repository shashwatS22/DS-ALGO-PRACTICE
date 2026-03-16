"""
Shortest Path Visiting All Nodes
Difficulty: Hard

Problem: Given an undirected graph with n nodes, find the shortest path that visits every node (can revisit).

Example 1:
  Input:  graph = [[1,2,3],[0],[0],[0]]...
  Output: 4

"""

def shortest_path_visiting_all_nodes() -> Any:  # specify return type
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
        graph = [[1, 2, 3], [0], [0], [0]]
        result = shortest_path_visiting_all_nodes(graph)
        try:
            assert result == 4, f'Test 1: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        graph = [[1, 2, 3], [0], [0], [0]]
        result = shortest_path_visiting_all_nodes(graph)
        try:
            assert result == 4, f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")