"""
Longest Increasing Subsequence
Difficulty: Medium

Problem: Return the length of the longest strictly increasing subsequence.

Example 1:
  Input:  nums = [10, 9, 2, 5, 3, 7, 101, 18]...
  Output: 4

Time: O(n log n), Space: O(n)

Explanation: [2,3,7,101] or [2,5,7,101].

"""

def longest_increasing_subsequence(nums: list[int]) -> Any:  # specify return type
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
        nums = [10, 9, 2, 5, 3, 7, 101, 18]
        result = longest_increasing_subsequence(nums)
        try:
            assert result == 4, f'Test 1: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        nums = [10, 9, 2, 5, 3, 7, 101, 18]
        result = longest_increasing_subsequence(nums)
        try:
            assert result == 4, f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")