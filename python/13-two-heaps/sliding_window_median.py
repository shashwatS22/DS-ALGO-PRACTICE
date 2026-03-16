"""
Sliding Window Median
Difficulty: Hard

Problem: Given an array and window size k, return the median of each window.

Example 1:
  Input:  nums = [1, 3, -1, -3, 5, 3, 6, 7] k = 3...
  Output: [1.0, -1.0, -1.0, 3.0, 5.0, 6.0]

Time: O(n log k), Space: O(k)

"""

def sliding_window_median(nums: list[int]) -> Any:  # specify return type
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
        nums = [1, 3, -1, -3, 5, 3, 6, 7]
        k = 3
        result = sliding_window_median(nums, k)
        try:
            assert result == [1.0, -1.0, -1.0, 3.0, 5.0, 6.0], f'Test 1: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        nums = [1, 3, -1, -3, 5, 3, 6, 7]
        k = 3
        result = sliding_window_median(nums, k)
        try:
            assert result == [1.0, -1.0, -1.0, 3.0, 5.0, 6.0], f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")