"""
Range Sum Query Mutable
Difficulty: Medium

Problem: Design a data structure that handles point updates and range sum queries on a mutable array.

Example 1:
  Input:  ["NumArray","sumRange","update","sumRange"] [[[1,3,5]],[0,2],[1,2],[0,2]]...
  Output: [null, 9, null, 8]

"""

def range_sum_query_mutable(s: str, t: str) -> Any:  # specify return type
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
        result = range_sum_query_mutable()
        try:
            assert result == '[null, 9, null, 8]', f'Test 1: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        nums = [1, 3, 5]
        result = range_sum_query_mutable(nums)
        try:
            assert result == '9, null, 8', f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")