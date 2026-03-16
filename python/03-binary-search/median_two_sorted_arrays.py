"""
Median of Two Sorted Arrays
Difficulty: Hard

Problem: Given two sorted arrays, find the median of the merged sorted array in O(log(m+n)).

Example 1:
  Input:  nums1 = [1, 3] nums2 = [2]...
  Output: 2.0

Example 2:
  Input:  nums1 = [1, 2] nums2 = [3, 4]...
  Output: 2.5

Time: O(log(min(m,n))), Space: O(1)

"""

def median_two_sorted_arrays(nums: list[int]) -> Any:  # specify return type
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
        nums1 = [1, 3]
        nums2 = [2]
        result = median_two_sorted_arrays(nums1, nums2)
        try:
            assert abs(result - 2.0) < 1e-5, f'Test {i}: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 2:
        pass  # skip in quick mode
    else:
        tests_run += 1
        nums1 = [1, 2]
        nums2 = [3, 4]
        result = median_two_sorted_arrays(nums1, nums2)
        try:
            assert abs(result - 2.5) < 1e-5, f'Test {i}: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 3 > 2:
        pass  # skip in quick mode
    else:
        tests_run += 1
        nums1 = [1]
        nums2 = []
        result = median_two_sorted_arrays(nums1, nums2)
        try:
            assert abs(result - 1.0) < 1e-5, f'Test {i}: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")