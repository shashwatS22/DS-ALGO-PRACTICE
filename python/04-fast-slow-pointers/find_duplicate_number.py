"""
Find the Duplicate Number
Difficulty: Medium

Problem: Given an array of n+1 integers where each integer is in [1,n], find the duplicate without modifying the array and using O(1) extra space.

Example 1:
  Input:  nums = [1, 3, 4, 2, 2]...
  Output: 2

Example 2:
  Input:  nums = [3, 1, 3, 4, 2]...
  Output: 3

Time: O(n), Space: O(1)

"""

def find_duplicate_number(nums: list[int]) -> Any:  # specify return type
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
        nums = [1, 3, 4, 2, 2]
        result = find_duplicate_number(nums)
        try:
            assert result == 2, f'Test 1: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 2:
        pass  # skip in quick mode
    else:
        tests_run += 1
        nums = [3, 1, 3, 4, 2]
        result = find_duplicate_number(nums)
        try:
            assert result == 3, f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 3 > 2:
        pass  # skip in quick mode
    else:
        tests_run += 1
        nums = [1, 3, 4, 2, 2]
        result = find_duplicate_number(nums)
        try:
            assert result == 2, f'Test 3: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 4 > 2:
        pass  # skip in quick mode
    else:
        tests_run += 1
        nums = [3, 1, 3, 4, 2]
        result = find_duplicate_number(nums)
        try:
            assert result == 3, f'Test 4: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")