"""
Kruskal's MST (Generic)
Difficulty: Medium

Problem: Given n nodes and weighted edges, find the total weight of the minimum spanning tree.

Example 1:
  Input:  n=4 edges=[[0,1,1],[0,2,4],[1,2,2],[1,3,5],[2,3,1]]...
  Output: 4  (edges: 0-1=1, 2-3=1, 1-2=2)

Time: O(E log E), Space: O(V)

"""

def kruskal_mst() -> Any:  # specify return type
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
        edges = [[0, 1, 1], [0, 2, 4], [1, 2, 2], [1, 3, 5], [2, 3, 1]]
        result = kruskal_mst(n, edges)
        try:
            assert result == '4  (edges: 0-1=1, 2-3=1, 1-2=2)', f'Test 1: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        n = 4
        edges = [[0, 1, 1], [0, 2, 4], [1, 2, 2], [1, 3, 5], [2, 3, 1]]
        result = kruskal_mst(n, edges)
        try:
            assert result == '4  (edges: 0-1=1, 2-3=1, 1-2=2)', f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")