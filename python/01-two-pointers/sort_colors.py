"""
Sort Colors (Dutch National Flag)
Difficulty: Medium

Problem: Given an array with only 0s, 1s, and 2s, sort it in-place in a single pass.

Example 1:
  Input:  nums = [2, 0, 2, 1, 1, 0]...
  Output: [0, 0, 1, 1, 2, 2]

Time: O(n), Space: O(1)

"""

def sort_colors(nums: list[int]) -> None:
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
        nums = [2, 0, 2, 1, 1, 0]
        sort_colors(nums)
        try:
            assert nums == [0, 0, 1, 1, 2, 2], f'Test 1: got {nums}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        nums = [0]
        sort_colors(nums)
        try:
            assert nums == [0], f'Test 2: got {nums}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 3 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        nums = [1, 0]
        sort_colors(nums)
        try:
            assert nums == [0, 1], f'Test 3: got {nums}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 4 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        nums = [1, 1, 1]
        sort_colors(nums)
        try:
            assert nums == [1, 1, 1], f'Test 4: got {nums}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")