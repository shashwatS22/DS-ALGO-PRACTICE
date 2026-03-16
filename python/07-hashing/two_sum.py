"""
Two Sum
Difficulty: Easy

Problem: Given an array and target, return indices of the two numbers that add to the target. Exactly one solution exists.

Example 1:
  Input:  nums = [2, 7, 11, 15] target = 9...
  Output: [0, 1]

Time: O(n), Space: O(n)

"""

def two_sum(nums: list[int], target: int) -> list[int]:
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
        nums = [2, 7, 11, 15]
        target = 9
        result = two_sum(nums, target)
        try:
            assert result == [0, 1], f'Test 1: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        nums = [2, 7, 11, 15]
        target = 9
        result = two_sum(nums, target)
        try:
            assert result == [0, 1], f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")