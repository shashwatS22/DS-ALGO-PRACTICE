"""
Find First and Last Position
Difficulty: Medium

Problem: Given a sorted array and a target, find the starting and ending position of the target. Return [-1,-1] if not found.

Example 1:
  Input:  nums = [5, 7, 7, 8, 8, 10] target = 8...
  Output: [3, 4]

Time: O(log n), Space: O(1)

"""

def find_first_last_position(nums: list[int], target: int) -> list[int]:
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
        nums = [5, 7, 7, 8, 8, 10]
        target = 8
        result = find_first_last_position(nums, target)
        try:
            assert result == [3, 4], f'Test 1: got {result}'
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
        result = find_first_last_position(nums, target)
        try:
            assert result == [0, 0], f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 3 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        nums = [1, 2, 3]
        target = 4
        result = find_first_last_position(nums, target)
        try:
            assert result == [-1, -1], f'Test 3: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")