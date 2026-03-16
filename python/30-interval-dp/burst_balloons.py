"""
Burst Balloons
Difficulty: Hard

Problem: n balloons each with a number. Burst them one at a time; you earn nums[left] × nums[i] × nums[right] coins. Maximize total coins.

Example 1:
  Input:  nums = [3, 1, 5, 8]...
  Output: 167

Explanation: Burst 1→3→5→8: 3×1×5 + 3×5×8 + 1×3×8 + 1×8×1 = 167.

"""

def burst_balloons(nums: list[int]) -> Any:  # specify return type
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
        nums = [3, 1, 5, 8]
        result = burst_balloons(nums)
        try:
            assert result == 167, f'Test 1: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        nums = [3, 1, 5, 8]
        result = burst_balloons(nums)
        try:
            assert result == 167, f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")