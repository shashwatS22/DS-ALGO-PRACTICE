"""
Jump Game VI
Difficulty: Medium

Problem: You start at index 0. At each step you can jump at most k positions forward. The score is the sum of values at each visited index. Return the maximum score.

Example 1:
  Input:  nums = [1, -1, -2, 4, -7, 3] k = 2...
  Output: 7

Time: O(n), Space: O(k)

Explanation: Path: 1 → -1 → 4 → 3 = 7.

"""

def jump_game_vi(nums: list[int]) -> Any:  # specify return type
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
        nums = [1, -1, -2, 4, -7, 3]
        k = 2
        result = jump_game_vi(nums, k)
        try:
            assert result == 7, f'Test 1: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        nums = [1, -1, -2, 4, -7, 3]
        k = 2
        result = jump_game_vi(nums, k)
        try:
            assert result == 7, f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")