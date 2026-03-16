"""
Find Pivot Index
Difficulty: Easy

Problem: Find the leftmost index where the sum of all numbers to its left equals the sum to its right.

Example 1:
  Input:  nums = [1, 7, 3, 6, 5, 6]...
  Output: 3

Time: O(n), Space: O(1)

Explanation: Left sum = 1+7+3 = 11, right sum = 5+6 = 11.

"""

def find_pivot_index(nums: list[int]) -> Any:  # specify return type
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
        nums = [1, 7, 3, 6, 5, 6]
        result = find_pivot_index(nums)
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
        nums = [1, 7, 3, 6, 5, 6]
        result = find_pivot_index(nums)
        try:
            assert result == 3, f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")