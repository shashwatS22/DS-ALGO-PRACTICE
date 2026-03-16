"""
Kth Largest Element in Array
Difficulty: Medium

Problem: Given an integer array and k, return the kth largest element (not kth distinct).

Example 1:
  Input:  nums = [3, 2, 1, 5, 6, 4] k = 2...
  Output: 5

Time: O(n log k), Space: O(k)

"""

def kth_largest(nums: list[int]) -> Any:  # specify return type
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
        nums = [3, 2, 1, 5, 6, 4]
        k = 2
        result = kth_largest(nums, k)
        try:
            assert result == 5, f'Test 1: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        nums = [3, 2, 1, 5, 6, 4]
        k = 2
        result = kth_largest(nums, k)
        try:
            assert result == 5, f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")