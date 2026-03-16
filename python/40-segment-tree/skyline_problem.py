"""
The Skyline Problem
Difficulty: Hard

Problem: Given buildings [left, right, height], compute the skyline (list of key points forming the silhouette).

Example 1:
  Input:  buildings = [[2,9,10],[3,7,15],[5,12,12],[15,20,10],[19,24,8]]...
  Output: [[2,10],[3,15],[7,12],[12,0],[15,10],[20,8],[24,0]]

"""

def skyline_problem() -> Any:  # specify return type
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
        buildings = [[2, 9, 10], [3, 7, 15], [5, 12, 12], [15, 20, 10], [19, 24, 8]]
        result = skyline_problem(buildings)
        try:
            assert result == [[2, 10], [3, 15], [7, 12], [12, 0], [15, 10], [20, 8], [24, 0]], f'Test 1: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        buildings = [[2, 9, 10], [3, 7, 15], [5, 12, 12], [15, 20, 10], [19, 24, 8]]
        result = skyline_problem(buildings)
        try:
            assert result == [[2, 10], [3, 15], [7, 12], [12, 0], [15, 10], [20, 8], [24, 0]], f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")