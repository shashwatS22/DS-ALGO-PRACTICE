"""
Kth Smallest Element in Sorted Matrix
Difficulty: Medium

Problem: Given an n×n matrix where each row and column is sorted, find the kth smallest element.

Example 1:
  Input:  matrix = [[1,5,9],[10,11,13],[12,13,15]] k = 8...
  Output: 13

"""

def kth_smallest_sorted_matrix() -> Any:  # specify return type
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
        matrix = [[1, 5, 9], [10, 11, 13], [12, 13, 15]]
        k = 8
        result = kth_smallest_sorted_matrix(matrix, k)
        try:
            assert result == 13, f'Test 1: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        matrix = [[1, 5, 9], [10, 11, 13], [12, 13, 15]]
        k = 8
        result = kth_smallest_sorted_matrix(matrix, k)
        try:
            assert result == 13, f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")