"""
Split Array Largest Sum
Difficulty: Hard

Problem: Given an integer array and m, split the array into m non-empty contiguous subarrays. Minimize the largest sum among the m subarrays.

Example 1:
  Input:  nums = [7, 2, 5, 10, 8] m = 2...
  Output: 18

Time: O(n log range), Space: O(1)

Explanation: Split into [7,2,5] and [10,8]. Largest sum = max(14, 18) = 18.

"""

def split_array_largest_sum(nums: list[int]) -> Any:  # specify return type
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
        nums = [7, 2, 5, 10, 8]
        m = 2
        result = split_array_largest_sum(nums, m)
        try:
            assert result == 18, f'Test 1: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        nums = [1]
        m = 1
        result = split_array_largest_sum(nums, m)
        try:
            assert result == 1, f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 3 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        nums = [1, 2]
        m = 2
        result = split_array_largest_sum(nums, m)
        try:
            assert result == 2, f'Test 3: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")