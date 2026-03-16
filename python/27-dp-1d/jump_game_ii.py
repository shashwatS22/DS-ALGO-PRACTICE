"""
Jump Game II
Difficulty: Medium

Problem: Given an array where nums[i] is the max jump from that position, return the minimum number of jumps to reach the last index.

Example 1:
  Input:  nums = [2, 3, 1, 1, 4]...
  Output: 2

Time: O(n), Space: O(1)

"""

def jump_game_ii(nums: list[int]) -> Any:  # specify return type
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
        nums = [2, 3, 1, 1, 4]
        result = jump_game_ii(nums)
        try:
            assert result == 2, f'Test 1: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        nums = [2, 3, 1, 1, 4]
        result = jump_game_ii(nums)
        try:
            assert result == 2, f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")