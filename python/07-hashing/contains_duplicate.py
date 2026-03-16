"""
Contains Duplicate
Difficulty: Easy

Problem: Return true if any value appears at least twice in the array.

Example 1:
  Input:  nums = [1, 2, 3, 1]...
  Output: true

Time: O(n), Space: O(n)

"""

def contains_duplicate(nums: list[int]) -> Any:  # specify return type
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
        nums = [1, 2, 3, 1]
        result = contains_duplicate(nums)
        try:
            assert result == True, f'Test 1: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        nums = [1, 2, 3, 1]
        result = contains_duplicate(nums)
        try:
            assert result == True, f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")