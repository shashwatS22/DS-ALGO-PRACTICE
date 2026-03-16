"""
Move Zeroes
Difficulty: Easy

Problem: Move all 0s to the end while maintaining the relative order of non-zero elements. Do this in-place.

Example 1:
  Input:  nums = [0, 1, 0, 3, 12]...
  Output: [1, 3, 12, 0, 0]

Time: O(n), Space: O(1)

"""

def move_zeroes(nums: list[int]) -> None:
    w = 0
    for i, x in enumerate(nums):
        if x != 0:
            nums[w], nums[i] = nums[i], nums[w]
            w += 1


if __name__ == "__main__":
    import sys
    quick = "--full" not in sys.argv
    passed = 0
    tests_run = 0
    if quick and 1 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        nums = [0, 1, 0, 3, 12]
        move_zeroes(nums)
        try:
            assert nums == [1, 3, 12, 0, 0], f'Test 1: got {nums}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        nums = [0, 1, 0, 3, 12]
        move_zeroes(nums)
        try:
            assert nums == [1, 3, 12, 0, 0], f'Test 2: got {nums}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 3 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        nums = []
        move_zeroes(nums)
        try:
            assert nums == [], f'Test 3: got {nums}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 4 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        nums = [1]
        move_zeroes(nums)
        try:
            assert nums == [1], f'Test 4: got {nums}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 5 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        nums = [0, 1]
        move_zeroes(nums)
        try:
            assert nums == [1, 0], f'Test 5: got {nums}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 6 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        nums = [0, 0, 0]
        move_zeroes(nums)
        try:
            assert nums == [0, 0, 0], f'Test 6: got {nums}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 7 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        nums = [1, 2, 3]
        move_zeroes(nums)
        try:
            assert nums == [1, 2, 3], f'Test 7: got {nums}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")