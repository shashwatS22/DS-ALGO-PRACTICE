"""
Next Greater Element I
Difficulty: Easy

Problem: nums1 is a subset of nums2. For each element in nums1, find the first greater element to its right in nums2. Return -1 if none exists.

Example 1:
  Input:  nums1 = [4, 1, 2] nums2 = [1, 3, 4, 2]...
  Output: [-1, 3, -1]

Time: O(n), Space: O(n)

"""

def next_greater_element_i(nums: list[int]) -> Any:  # specify return type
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
        nums1 = [4, 1, 2]
        nums2 = [1, 3, 4, 2]
        result = next_greater_element_i(nums1, nums2)
        try:
            assert result == [-1, 3, -1], f'Test 1: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        nums1 = [4, 1, 2]
        nums2 = [1, 3, 4, 2]
        result = next_greater_element_i(nums1, nums2)
        try:
            assert result == [-1, 3, -1], f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")