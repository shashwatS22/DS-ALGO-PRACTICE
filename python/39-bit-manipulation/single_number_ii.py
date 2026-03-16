"""
Single Number II
Difficulty: Medium

Problem: Every element appears three times except one. Find it in O(1) space.

Example 1:
  Input:  nums = [2, 2, 3, 2]...
  Output: 3

"""

def single_number_ii(nums: list[int]) -> Any:  # specify return type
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
        nums = [2, 2, 3, 2]
        result = single_number_ii(nums)
        try:
            assert result == 3, f'Test 1: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        nums = [2, 2, 3, 2]
        result = single_number_ii(nums)
        try:
            assert result == 3, f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")