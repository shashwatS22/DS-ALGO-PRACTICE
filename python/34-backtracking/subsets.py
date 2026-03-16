"""
Subsets
Difficulty: Medium

Problem: Given an integer array of unique elements, return all possible subsets (power set).

Example 1:
  Input:  nums = [1, 2, 3]...
  Output: [[], [1], [2], [3], [1,2], [1,3], [2,3], [1,2,3]]

Time: O(n × 2ⁿ), Space: O(n)

"""

def subsets(nums: list[int]) -> Any:  # specify return type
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
        nums = [1, 2, 3]
        result = subsets(nums)
        try:
            assert result == [[], [1], [2], [3], [1, 2], [1, 3], [2, 3], [1, 2, 3]], f'Test 1: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        nums = [1, 2, 3]
        result = subsets(nums)
        try:
            assert result == [[], [1], [2], [3], [1, 2], [1, 3], [2, 3], [1, 2, 3]], f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")