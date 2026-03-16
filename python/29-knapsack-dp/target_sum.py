"""
Target Sum
Difficulty: Medium

Problem: Given nums and target, assign '+' or '-' to each num. Return the count of ways to reach the target sum.

Example 1:
  Input:  nums = [1, 1, 1, 1, 1] target = 3...
  Output: 5

Time: O(n × sum), Space: O(sum)

"""

def target_sum(nums: list[int], target: int) -> list[int]:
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
        nums = [1, 1, 1, 1, 1]
        target = 3
        result = target_sum(nums, target)
        try:
            assert result == 5, f'Test 1: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        nums = [1, 1, 1, 1, 1]
        target = 3
        result = target_sum(nums, target)
        try:
            assert result == 5, f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")