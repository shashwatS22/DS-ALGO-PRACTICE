"""
K Closest Points to Origin
Difficulty: Medium

Problem: Given an array of points on an X-Y plane, return the k closest points to the origin.

Example 1:
  Input:  points = [[1,3],[-2,2]] k = 1...
  Output: [[-2,2]]

Time: O(n log k), Space: O(k)

Explanation: Distance of [1,3] = √10, distance of [-2,2] = √8. Closer is [-2,2].

"""

def k_closest_points(s: str, t: str) -> Any:  # specify return type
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
        points = [[1, 3], [-2, 2]]
        k = 1
        result = k_closest_points(points, k)
        try:
            assert result == [[-2, 2]], f'Test 1: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        points = [[3, 3], [5, -1], [-2, 4]]
        k = 2
        result = k_closest_points(points, k)
        try:
            assert result == [[3, 3], [-2, 4]], f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")