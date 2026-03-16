"""
2D Range Sum Query
Difficulty: Medium

Problem: Given a 2D matrix, handle multiple sumRegion(row1,col1,row2,col2) queries returning the sum of elements in the rectangle from (row1,col1) to (row2,col2).

Example 1:
  Input:  matrix = [   [3, 0, 1, 4, 2],   [5, 6, 3, 2, 1],   [1, 2, 0, 1, 5],   [4, 1, 0, ...
  Output: 8

Time: O(mn) build, O(1) query, Space: O(mn)

"""

def range_sum_query_2d(s: str, t: str) -> Any:  # specify return type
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
        query = sumRegion(2,1,4,3)
        result = range_sum_query_2d(matrix, query)
        try:
            assert result == 8, f'Test 1: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        matrix = [
        query = sumRegion(2,1,4,3)
        result = range_sum_query_2d(matrix, query)
        try:
            assert result == 8, f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")