"""
Search in Rotated Sorted Array
Difficulty: Medium

Problem: A sorted array was rotated at an unknown pivot. Given the rotated array and a target, return the index or -1.

Example 1:
  Input:  nums = [4, 5, 6, 7, 0, 1, 2] target = 0...
  Output: 4

Time: O(log n), Space: O(1)

"""

def search_in_rotated_sorted_array(nums: list[int], target: int) -> list[int]:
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
        nums = [4, 5, 6, 7, 0, 1, 2]
        target = 0
        result = search_in_rotated_sorted_array(nums, target)
        try:
            assert result == 4, f'Test 1: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        nums = [1]
        target = 1
        result = search_in_rotated_sorted_array(nums, target)
        try:
            assert result == 0, f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 3 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        nums = [1]
        target = 0
        result = search_in_rotated_sorted_array(nums, target)
        try:
            assert result == -1, f'Test 3: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")