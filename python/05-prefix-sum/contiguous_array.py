"""
Contiguous Array
Difficulty: Medium

Problem: Given a binary array, find the maximum length subarray with an equal number of 0s and 1s.

Example 1:
  Input:  nums = [0, 1, 0]...
  Output: 2

Example 2:
  Input:  nums = [0, 1, 0, 0, 1, 1, 0]...
  Output: 6

Time: O(n), Space: O(n)

"""

def contiguous_array(nums: list[int]) -> Any:  # specify return type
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
        nums = [0, 1, 0]
        result = contiguous_array(nums)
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
        nums = [0, 1, 0, 0, 1, 1, 0]
        result = contiguous_array(nums)
        try:
            assert result == 6, f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 3 > 2:
        pass  # skip in quick mode
    else:
        tests_run += 1
        nums = [0, 1, 0]
        result = contiguous_array(nums)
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
        nums = [0, 1, 0, 0, 1, 1, 0]
        result = contiguous_array(nums)
        try:
            assert result == 6, f'Test 4: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")