"""
Sort an Array
Difficulty: Medium

Problem: Sort an array in ascending order using merge sort (not built-in sort).

Example 1:
  Input:  nums = [5, 2, 3, 1]...
  Output: [1, 2, 3, 5]

"""

def sort_array(nums: list[int]) -> Any:  # specify return type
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
        nums = [5, 2, 3, 1]
        result = sort_array(nums)
        try:
            assert result == [1, 2, 3, 5], f'Test 1: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        nums = [5, 1, 1, 2, 0, 0]
        result = sort_array(nums)
        try:
            assert result == [0, 0, 1, 1, 2, 5], f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")