"""
Reverse Pairs
Difficulty: Hard

Problem: Return the number of reverse pairs where i < j and nums[i] > 2 × nums[j].

Example 1:
  Input:  nums = [1, 3, 2, 3, 1]...
  Output: 2

"""

def reverse_pairs(nums: list[int]) -> Any:  # specify return type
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
        nums = [1, 3, 2, 3, 1]
        result = reverse_pairs(nums)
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
        nums = [2, 4, 3, 5, 1]
        result = reverse_pairs(nums)
        try:
            assert result == 3, f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")