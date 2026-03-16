"""
Find the City With Smallest Number of Neighbors
Difficulty: Medium

Problem: Given n cities and weighted edges, find the city with the fewest cities reachable within distanceThreshold. If tie, return the city with the largest number.

Example 1:
  Input:  n=4, edges=[[0,1,3],[1,2,1],[1,3,4],[2,3,1]] distanceThreshold=4...
  Output: 3

Time: O(V³), Space: O(V²)

"""

def find_city_smallest_neighbors(s: str, t: str) -> Any:  # specify return type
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
        edges = [[0, 1, 3], [1, 2, 1], [1, 3, 4], [2, 3, 1]]
        distanceThreshold = 4
        result = find_city_smallest_neighbors(n, edges, distanceThreshold)
        try:
            assert result == 3, f'Test 1: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        n = 4
        edges = [[0, 1, 3], [1, 2, 1], [1, 3, 4], [2, 3, 1]]
        distanceThreshold = 4
        result = find_city_smallest_neighbors(n, edges, distanceThreshold)
        try:
            assert result == 3, f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")