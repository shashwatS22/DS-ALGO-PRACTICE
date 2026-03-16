"""
Subsets II (with duplicates)
Difficulty: Medium

Problem: Given an array that may contain duplicates, return all unique subsets.

Example 1:
  Input:  nums = [1, 2, 2]...
  Output: [[], [1], [2], [1,2], [2,2], [1,2,2]]

Time: O(n × 2ⁿ), Space: O(n)

"""

def subsets_ii(nums: list[int]) -> Any:  # specify return type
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
        nums = [1, 2, 2]
        result = subsets_ii(nums)
        try:
            assert result == [[], [1], [2], [1, 2], [2, 2], [1, 2, 2]], f'Test 1: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        nums = [1, 2, 2]
        result = subsets_ii(nums)
        try:
            assert result == [[], [1], [2], [1, 2], [2, 2], [1, 2, 2]], f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")