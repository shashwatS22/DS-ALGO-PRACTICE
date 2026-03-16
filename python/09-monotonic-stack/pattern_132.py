"""
132 Pattern
Difficulty: Medium

Problem: Given an array, return true if there exist indices i < j < k such that nums[i] < nums[k] < nums[j].

Example 1:
  Input:  nums = [3, 1, 4, 2]...
  Output: true

Example 2:
  Input:  nums = [-1, 3, 2, 0]...
  Output: true

Time: O(n), Space: O(n)

"""

def pattern_132(nums: list[int]) -> Any:  # specify return type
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
        nums = [3, 1, 4, 2]
        result = pattern_132(nums)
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
        nums = [-1, 3, 2, 0]
        result = pattern_132(nums)
        try:
            assert result == True, f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 3 > 2:
        pass  # skip in quick mode
    else:
        tests_run += 1
        nums = [3, 1, 4, 2]
        result = pattern_132(nums)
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
        nums = [-1, 3, 2, 0]
        result = pattern_132(nums)
        try:
            assert result == True, f'Test 4: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")