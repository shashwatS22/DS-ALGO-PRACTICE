"""
Missing Number
Difficulty: Easy

Problem: Given an array containing n distinct numbers in range [0,n], find the missing number.

Example 1:
  Input:  nums = [3, 0, 1]...
  Output: 2

Time: O(n), Space: O(1)

"""

def missing_number(nums: list[int]) -> Any:  # specify return type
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
        nums = [3, 0, 1]
        result = missing_number(nums)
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
        nums = [3, 0, 1]
        result = missing_number(nums)
        try:
            assert result == 2, f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")