"""
Squares of a Sorted Array
Difficulty: Easy

Problem: Given an integer array sorted in non-decreasing order (may have negatives), return an array of the squares of each number, also in non-decreasing order.

Example 1:
  Input:  nums = [-4, -1, 0, 3, 10]...
  Output: [0, 1, 9, 16, 100]

Time: O(n), Space: O(n)

"""

def squares_of_sorted_array(nums: list[int]) -> Any:  # specify return type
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
        nums = [-4, -1, 0, 3, 10]
        result = squares_of_sorted_array(nums)
        try:
            assert result == [0, 1, 9, 16, 100], f'Test 1: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        nums = [0]
        result = squares_of_sorted_array(nums)
        try:
            assert result == [0], f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 3 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        nums = [-1, 0, 1]
        result = squares_of_sorted_array(nums)
        try:
            assert result == [0, 1, 1], f'Test 3: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")