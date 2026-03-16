"""
Clone Graph
Difficulty: Medium

Problem: Given a reference to a node in a connected undirected graph, return a deep copy.

Example 1:
  Input:  adjList = [[2,4],[1,3],[2,4],[1,3]]...
  Output: [[2,4],[1,3],[2,4],[1,3]]  (deep copy)

Time: O(V+E), Space: O(V)

"""

def clone_graph(s: str, t: str) -> Any:  # specify return type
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
        adjList = [[2, 4], [1, 3], [2, 4], [1, 3]]
        result = clone_graph(adjList)
        try:
            assert result == '[[2,4],[1,3],[2,4],[1,3]]  (deep copy)', f'Test 1: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        adjList = [[2, 4], [1, 3], [2, 4], [1, 3]]
        result = clone_graph(adjList)
        try:
            assert result == '[[2,4],[1,3],[2,4],[1,3]]  (deep copy)', f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")