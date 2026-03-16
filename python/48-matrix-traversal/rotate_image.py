"""
Rotate Image
Difficulty: Medium

Problem: Rotate an n×n matrix 90 degrees clockwise in-place.

Example 1:
  Input:  matrix = [[1,2,3],[4,5,6],[7,8,9]]...
  Output: [[7,4,1],[8,5,2],[9,6,3]]

Time: O(n²), Space: O(1)

"""

def rotate_image() -> Any:  # specify return type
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
        matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
        result = rotate_image(matrix)
        try:
            assert result == [[7, 4, 1], [8, 5, 2], [9, 6, 3]], f'Test 1: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
        result = rotate_image(matrix)
        try:
            assert result == [[7, 4, 1], [8, 5, 2], [9, 6, 3]], f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")