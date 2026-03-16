"""
Count of Smaller Numbers After Self
Difficulty: Hard

Problem: For each element, count how many numbers to its right are smaller.

Example 1:
  Input:  nums = [5, 2, 6, 1]...
  Output: [2, 1, 1, 0]

"""

def count_smaller_after_self(nums: list[int]) -> Any:  # specify return type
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
        nums = [5, 2, 6, 1]
        result = count_smaller_after_self(nums)
        try:
            assert result == [2, 1, 1, 0], f'Test 1: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        nums = [5, 2, 6, 1]
        result = count_smaller_after_self(nums)
        try:
            assert result == [2, 1, 1, 0], f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")