"""
Range Sum Query
Difficulty: Easy

Problem: Given an integer array, handle multiple sumRange(left, right) queries returning the sum of elements between left and right indices inclusive.

Example 1:
  Input:  nums = [-2, 0, 3, -5, 2, -1] queries = [sumRange(0,2), sumRange(2,5), sumRange(0...
  Output: [1, -1, -3]

Time: O(n) build, O(1) query, Space: O(n)

"""

def range_sum_query(nums: list[int]) -> Any:  # specify return type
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
        nums = [-2, 0, 3, -5, 2, -1]
        queries = [sumRange(0,2), sumRange(2,5), sumRange(0,5)]
        result = range_sum_query(nums, queries)
        try:
            assert result == [1, -1, -3], f'Test 1: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        nums = [-2, 0, 3, -5, 2, -1]
        queries = [sumRange(0,2), sumRange(2,5), sumRange(0,5)]
        result = range_sum_query(nums, queries)
        try:
            assert result == [1, -1, -3], f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")