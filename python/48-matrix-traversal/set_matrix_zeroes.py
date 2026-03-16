"""
Set Matrix Zeroes
Difficulty: Medium

Problem: If an element is 0, set its entire row and column to 0. Do it in-place.

Example 1:
  Input:  matrix = [[1,1,1],[1,0,1],[1,1,1]]...
  Output: [[1,0,1],[0,0,0],[1,0,1]]

Time: O(mn), Space: O(1)

"""

def set_matrix_zeroes() -> Any:  # specify return type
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
        matrix = [[1, 1, 1], [1, 0, 1], [1, 1, 1]]
        result = set_matrix_zeroes(matrix)
        try:
            assert result == [[1, 0, 1], [0, 0, 0], [1, 0, 1]], f'Test 1: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        matrix = [[1, 1, 1], [1, 0, 1], [1, 1, 1]]
        result = set_matrix_zeroes(matrix)
        try:
            assert result == [[1, 0, 1], [0, 0, 0], [1, 0, 1]], f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")