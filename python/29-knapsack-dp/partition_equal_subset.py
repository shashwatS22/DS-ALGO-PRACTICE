"""
Partition Equal Subset Sum
Difficulty: Medium

Problem: Return true if the array can be partitioned into two subsets with equal sums.

Example 1:
  Input:  nums = [1, 5, 11, 5]...
  Output: true

Time: O(n × sum), Space: O(sum)

Explanation: [1,5,5] and [11].

"""

def partition_equal_subset(nums: list[int]) -> Any:  # specify return type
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
        nums = [1, 5, 11, 5]
        result = partition_equal_subset(nums)
        try:
            assert result == True, f'Test 1: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        nums = [1, 5, 11, 5]
        result = partition_equal_subset(nums)
        try:
            assert result == True, f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")