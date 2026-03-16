"""
Search a 2D Matrix II
Difficulty: Medium

Problem: Search a matrix where each row and column is sorted. Return true if target exists. Solve in O(m+n).

Example 1:
  Input:  matrix = [   [1,  4,  7, 11, 15],   [2,  5,  8, 12, 19],   [3,  6,  9, 16, 22], ...
  Output: true

Time: O(m+n), Space: O(1)

"""

def search_2d_matrix_ii() -> Any:  # specify return type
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
        matrix = [
        target = 5
        result = search_2d_matrix_ii(matrix, target)
        try:
            assert result == True, f'Test 1: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        matrix = [
        target = 5
        result = search_2d_matrix_ii(matrix, target)
        try:
            assert result == True, f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")