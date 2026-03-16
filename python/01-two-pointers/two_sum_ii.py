"""
Two Sum II (Sorted Array)
Difficulty: Easy

Problem: Given a 1-indexed sorted array and a target, return the indices of the two numbers that add up to the target. Exactly one solution exists.

Example 1:
  Input:  numbers = [2, 7, 11, 15] target = 9...
  Output: [1, 2]

Time: O(n), Space: O(1)

Explanation: numbers[1] + numbers[2] = 2 + 7 = 9.

"""

def two_sum_ii(numbers: list[int], target: int) -> list[int]:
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
        numbers = [2, 7, 11, 15]
        target = 9
        result = two_sum_ii(numbers, target)
        try:
            assert result == [1, 2], f'Test 1: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        numbers = [1, 2]
        target = 3
        result = two_sum_ii(numbers, target)
        try:
            assert result == [1, 2], f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 3 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        numbers = [1, 2, 3, 4]
        target = 7
        result = two_sum_ii(numbers, target)
        try:
            assert result == [3, 4], f'Test 3: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")