"""
4Sum
Difficulty: Hard

Problem: Given an integer array and a target, return all unique quadruplets that sum to target.

Example 1:
  Input:  nums = [1, 0, -1, 0, -2, 2] target = 0...
  Output: [[-2, -1, 1, 2], [-2, 0, 0, 2], [-1, 0, 0, 1]]

Time: O(n³), Space: O(1)

"""

def four_sum(nums: list[int], target: int) -> list[int]:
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
        nums = [1, 0, -1, 0, -2, 2]
        target = 0
        result = four_sum(nums, target)
        try:
            got = sorted([sorted(x) for x in result])
            exp = sorted([sorted(x) for x in [[-2, -1, 1, 2], [-2, 0, 0, 2], [-1, 0, 0, 1]]])
            assert got == exp, f'Test {i}: got {got}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        nums = [1, 0, -1, 0]
        target = 0
        result = four_sum(nums, target)
        try:
            got = sorted([sorted(x) for x in result])
            exp = sorted([sorted(x) for x in [[-1, 0, 0, 1]]])
            assert got == exp, f'Test {i}: got {got}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")