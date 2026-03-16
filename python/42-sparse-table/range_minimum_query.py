"""
Range Minimum Query
Difficulty: Medium

Problem: Given an array and multiple queries of the form (l, r), answer each in O(1) after O(n log n) preprocessing. Return the minimum in arr[l..r].

Example 1:
  Input:  arr = [2, 4, 3, 1, 6, 7, 8, 9, 1, 7] queries = [(0,4),(4,7),(2,9)]...
  Output: [1, 6, 1]

"""

def range_minimum_query() -> Any:  # specify return type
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
        arr = [2, 4, 3, 1, 6, 7, 8, 9, 1, 7]
        queries = [(0, 4), (4, 7), (2, 9)]
        result = range_minimum_query(arr, queries)
        try:
            assert result == [1, 6, 1], f'Test 1: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        arr = [2, 4, 3, 1, 6, 7, 8, 9, 1, 7]
        queries = [(0, 4), (4, 7), (2, 9)]
        result = range_minimum_query(arr, queries)
        try:
            assert result == [1, 6, 1], f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")