"""
Find Minimum in Rotated Sorted Array
Difficulty: Medium

Problem: Given a rotated sorted array of unique elements, find the minimum element.

Example 1:
  Input:  nums = [3, 4, 5, 1, 2]...
  Output: 1

Time: O(log n), Space: O(1)

"""

def find_min_rotated(nums: list[int]) -> Any:  # specify return type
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
        nums = [3, 4, 5, 1, 2]
        result = find_min_rotated(nums)
        try:
            assert result == 1, f'Test 1: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        nums = [1]
        result = find_min_rotated(nums)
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
        nums = [2, 1]
        result = find_min_rotated(nums)
        try:
            assert result == 1, f'Test 3: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")