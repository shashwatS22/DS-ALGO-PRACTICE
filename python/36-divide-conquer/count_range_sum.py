"""
Count of Range Sum
Difficulty: Hard

Problem: Given an array and range [lower, upper], count the number of range sums that lie in [lower, upper]. Use D&C over prefix sums.

Example 1:
  Input:  nums = [-2, 5, -1] lower = -2, upper = 2...
  Output: 3

"""

def count_range_sum(nums: list[int]) -> Any:  # specify return type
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
        nums = [-2, 5, -1]
        lower = -2
        upper = 2
        result = count_range_sum(nums, lower, upper)
        try:
            assert result == 3, f'Test 1: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        nums = [-2, 5, -1]
        lower = -2
        upper = 2
        result = count_range_sum(nums, lower, upper)
        try:
            assert result == 3, f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")