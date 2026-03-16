"""
Binary Search
Difficulty: Easy

Problem: Given a sorted array of distinct integers and a target, return the index of the target. Return -1 if not found.

Example 1:
  Input:  nums = [-1, 0, 3, 5, 9, 12] target = 9...
  Output: 4

Time: O(log n), Space: O(1)

"""

def binary_search(nums: list[int], target: int) -> list[int]:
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
        nums = [-1, 0, 3, 5, 9, 12]
        target = 9
        result = binary_search(nums, target)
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
        nums = [5]
        target = 5
        result = binary_search(nums, target)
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
        nums = [5]
        target = 3
        result = binary_search(nums, target)
        try:
            assert result == -1, f'Test 3: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 4 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        nums = [1, 2, 3]
        target = 1
        result = binary_search(nums, target)
        try:
            assert result == 0, f'Test 4: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 5 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        nums = [1, 2, 3]
        target = 3
        result = binary_search(nums, target)
        try:
            assert result == 2, f'Test 5: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 6 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        nums = [1, 2, 4]
        target = 3
        result = binary_search(nums, target)
        try:
            assert result == -1, f'Test 6: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")