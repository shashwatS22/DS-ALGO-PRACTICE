"""
Jump Game
Difficulty: Medium

Problem: Given nums[i] = max jump length at index i, return true if you can reach the last index.

Example 1:
  Input:  nums = [2, 3, 1, 1, 4]...
  Output: true

Example 2:
  Input:  nums = [3, 2, 1, 0, 4]...
  Output: false

Time: O(n), Space: O(1)

"""

def jump_game(nums: list[int]) -> Any:  # specify return type
    pass


if __name__ == "__main__":
    import sys
    quick = "--full" not in sys.argv
    passed = 0
    tests_run = 0
    if quick and 1 > 2:
        pass  # skip in quick mode
    else:
        tests_run += 1
        nums = [2, 3, 1, 1, 4]
        result = jump_game(nums)
        try:
            assert result == True, f'Test 1: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 2:
        pass  # skip in quick mode
    else:
        tests_run += 1
        nums = [3, 2, 1, 0, 4]
        result = jump_game(nums)
        try:
            assert result == False, f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 3 > 2:
        pass  # skip in quick mode
    else:
        tests_run += 1
        nums = [2, 3, 1, 1, 4]
        result = jump_game(nums)
        try:
            assert result == True, f'Test 3: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 4 > 2:
        pass  # skip in quick mode
    else:
        tests_run += 1
        nums = [3, 2, 1, 0, 4]
        result = jump_game(nums)
        try:
            assert result == False, f'Test 4: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")