"""
Longest Continuous Subarray With Absolute Diff ≤ Limit
Difficulty: Medium

Problem: Given an integer array and limit, return the size of the longest subarray where the absolute difference between any two elements is ≤ limit.

Example 1:
  Input:  nums = [8, 2, 4, 7] limit = 4...
  Output: 2

Example 2:
  Input:  nums = [10, 1, 2, 4, 7, 2] limit = 5...
  Output: 4

Time: O(n), Space: O(k)

"""

def longest_continuous_subarray(nums: list[int]) -> Any:  # specify return type
    pass


if __name__ == "__main__":
    import sys
    quick = "--full" not in sys.argv
    passed = 0
    tests_run = 0
    if quick and 1 > 2:
        pass  # skip in quick mode
    else:
        tests_run += 1
        nums = [8, 2, 4, 7]
        limit = 4
        result = longest_continuous_subarray(nums, limit)
        try:
            assert result == 2, f'Test 1: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 2:
        pass  # skip in quick mode
    else:
        tests_run += 1
        nums = [10, 1, 2, 4, 7, 2]
        limit = 5
        result = longest_continuous_subarray(nums, limit)
        try:
            assert result == 4, f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 3 > 2:
        pass  # skip in quick mode
    else:
        tests_run += 1
        nums = [8, 2, 4, 7]
        limit = 4
        result = longest_continuous_subarray(nums, limit)
        try:
            assert result == 2, f'Test 3: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 4 > 2:
        pass  # skip in quick mode
    else:
        tests_run += 1
        nums = [10, 1, 2, 4, 7, 2]
        limit = 5
        result = longest_continuous_subarray(nums, limit)
        try:
            assert result == 4, f'Test 4: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")