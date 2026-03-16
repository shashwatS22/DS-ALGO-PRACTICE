"""
Range Maximum Query
Difficulty: Medium

Problem: Same as Q1 but for maximum.

Example 1:
  Input:  arr = [1, 3, 2, 7, 9, 11, 3, 5, 8] query = (1, 6)...
  Output: 11

"""

def range_maximum_query() -> Any:  # specify return type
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
        arr = [1, 3, 2, 7, 9, 11, 3, 5, 8]
        query = (1, 6)
        result = range_maximum_query(arr, query)
        try:
            assert result == 11, f'Test 1: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        arr = [1, 3, 2, 7, 9, 11, 3, 5, 8]
        query = (1, 6)
        result = range_maximum_query(arr, query)
        try:
            assert result == 11, f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")