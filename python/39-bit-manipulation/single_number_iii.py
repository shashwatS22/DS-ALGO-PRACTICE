"""
Single Number III
Difficulty: Medium

Problem: Every element appears twice except two. Find both numbers.

Example 1:
  Input:  nums = [1, 2, 1, 3, 2, 5]...
  Output: [3, 5]

"""

def single_number_iii(nums: list[int]) -> Any:  # specify return type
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
        nums = [1, 2, 1, 3, 2, 5]
        result = single_number_iii(nums)
        try:
            assert result == [3, 5], f'Test 1: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        nums = [1, 2, 1, 3, 2, 5]
        result = single_number_iii(nums)
        try:
            assert result == [3, 5], f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")