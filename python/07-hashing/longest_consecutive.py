"""
Longest Consecutive Sequence
Difficulty: Medium

Problem: Given an unsorted array of integers, return the length of the longest consecutive elements sequence in O(n).

Example 1:
  Input:  nums = [100, 4, 200, 1, 3, 2]...
  Output: 4

Time: O(n), Space: O(n)

Explanation: [1,2,3,4] is the longest consecutive sequence.

"""

def longest_consecutive(nums: list[int]) -> Any:  # specify return type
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
        nums = [100, 4, 200, 1, 3, 2]
        result = longest_consecutive(nums)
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
        nums = [100, 4, 200, 1, 3, 2]
        result = longest_consecutive(nums)
        try:
            assert result == 4, f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")