"""
Sliding Window Maximum
Difficulty: Hard

Problem: Given an integer array and window size k, return the maximum in each sliding window of size k.

Example 1:
  Input:  nums = [1, 3, -1, -3, 5, 3, 6, 7] k = 3...
  Output: [3, 3, 5, 5, 6, 7]

Time: O(n), Space: O(k)

"""

def sliding_window_maximum(nums: list[int]) -> Any:  # specify return type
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
        result = sliding_window_maximum(nums, k)
        try:
            assert result == [3, 3, 5, 5, 6, 7], f'Test 1: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        nums = [1, 2]
        k = 2
        result = sliding_window_maximum(nums, k)
        try:
            assert result == [2], f'Test 2: got {result}'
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
        result = sliding_window_maximum(nums, k)
        try:
            assert result == [3], f'Test 3: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")