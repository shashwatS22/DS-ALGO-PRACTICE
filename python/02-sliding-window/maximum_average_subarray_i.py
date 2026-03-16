"""
Maximum Average Subarray I
Difficulty: Easy

Problem: Given an integer array and k, find a contiguous subarray of length k with the maximum average value.

Example 1:
  Input:  nums = [1, 12, -5, -6, 50, 3] k = 4...
  Output: 12.75

Time: O(n), Space: O(1)

Explanation: [12, -5, -6, 50] has average (12-5-6+50)/4 = 12.75.

"""

def maximum_average_subarray_i(nums: list[int]) -> Any:  # specify return type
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
        nums = [1, 12, -5, -6, 50, 3]
        k = 4
        result = maximum_average_subarray_i(nums, k)
        try:
            assert abs(result - 12.75) < 1e-5, f'Test {i}: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        nums = [1]
        k = 1
        result = maximum_average_subarray_i(nums, k)
        try:
            assert abs(result - 1.0) < 1e-5, f'Test {i}: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 3 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        nums = [1, 2, 3]
        k = 3
        result = maximum_average_subarray_i(nums, k)
        try:
            assert abs(result - 2.0) < 1e-5, f'Test {i}: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")