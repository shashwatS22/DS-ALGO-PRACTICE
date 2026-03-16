"""
Subarray Sums Divisible by K
Difficulty: Medium

Problem: Given an integer array and k, return the number of non-empty subarrays with a sum divisible by k.

Example 1:
  Input:  nums = [4, 5, 0, -2, -3, 1] k = 5...
  Output: 7

Time: O(n), Space: O(k)

"""

def subarray_sums_divisible_by_k(nums: list[int]) -> Any:  # specify return type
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
        nums = [4, 5, 0, -2, -3, 1]
        k = 5
        result = subarray_sums_divisible_by_k(nums, k)
        try:
            assert result == 7, f'Test 1: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        nums = [4, 5, 0, -2, -3, 1]
        k = 5
        result = subarray_sums_divisible_by_k(nums, k)
        try:
            assert result == 7, f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")