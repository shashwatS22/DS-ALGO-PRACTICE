"""
Convert Sorted Array to BST
Difficulty: Easy

Problem: Given a sorted array in ascending order, construct a height-balanced BST.

Example 1:
  Input:  nums = [-10, -3, 0, 5, 9]...
  Output: [0, -3, 9, -10, null, 5]  (one valid answer)

"""

def sorted_array_to_bst(nums: list[int]) -> Any:  # specify return type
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
        nums = [-10, -3, 0, 5, 9]
        result = sorted_array_to_bst(nums)
        try:
            assert result == '[0, -3, 9, -10, null, 5]  (one valid answer)', f'Test 1: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        nums = [-10, -3, 0, 5, 9]
        result = sorted_array_to_bst(nums)
        try:
            assert result == '[0, -3, 9, -10, null, 5]  (one valid answer)', f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")