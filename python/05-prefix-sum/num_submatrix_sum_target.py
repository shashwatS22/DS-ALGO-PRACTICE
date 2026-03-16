"""
Number of Submatrices That Sum to Target
Difficulty: Hard

Problem: Given a matrix and a target, return the number of non-empty submatrices that sum to target.

Example 1:
  Input:  matrix = [[0,1,0],[1,1,1],[0,1,0]] target = 0...
  Output: 4

Time: O(m²n), Space: O(mn)

"""

def num_submatrix_sum_target() -> Any:  # specify return type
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
        matrix = [[0, 1, 0], [1, 1, 1], [0, 1, 0]]
        target = 0
        result = num_submatrix_sum_target(matrix, target)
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
        matrix = [[0, 1, 0], [1, 1, 1], [0, 1, 0]]
        target = 0
        result = num_submatrix_sum_target(matrix, target)
        try:
            assert result == 4, f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")