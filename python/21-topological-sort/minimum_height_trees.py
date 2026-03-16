"""
Minimum Height Trees
Difficulty: Medium

Problem: Given a tree (undirected connected graph with n-1 edges), find all root nodes that give the minimum height tree.

Example 1:
  Input:  n = 4 edges = [[1,0],[1,2],[1,3]]...
  Output: [1]

Time: O(V), Space: O(V)

"""

def minimum_height_trees() -> Any:  # specify return type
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
        edges = [[1, 0], [1, 2], [1, 3]]
        result = minimum_height_trees(n, edges)
        try:
            assert result == [1], f'Test 1: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        n = 4
        edges = [[1, 0], [1, 2], [1, 3]]
        result = minimum_height_trees(n, edges)
        try:
            assert result == [1], f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")