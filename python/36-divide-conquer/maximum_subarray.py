"""
Maximum Subarray (D&C approach)
Difficulty: Medium

Problem: Find the contiguous subarray with the largest sum (solve using divide and conquer).

Example 1:
  Input:  nums = [-2, 1, -3, 4, -1, 2, 1, -5, 4]...
  Output: 6

Explanation: [4,-1,2,1] has sum 6.

"""

def maximum_subarray(nums: list[int]) -> Any:  # specify return type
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
        nums = [-2, 1, -3, 4, -1, 2, 1, -5, 4]
        result = maximum_subarray(nums)
        try:
            assert result == 6, f'Test 1: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        nums = [-2, 1, -3, 4, -1, 2, 1, -5, 4]
        result = maximum_subarray(nums)
        try:
            assert result == 6, f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")