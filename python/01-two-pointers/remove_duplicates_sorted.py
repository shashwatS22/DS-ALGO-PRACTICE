"""
Remove Duplicates from Sorted Array
Difficulty: Easy

Problem: Given a sorted array, remove duplicates in-place so each element appears only once. Return the count of unique elements. The first k elements of the array should hold the result.

Example 1:
  Input:  nums = [1, 1, 2, 3, 3, 4]...
  Output: k = 4, nums = [1, 2, 3, 4, _, _]

Time: O(n), Space: O(1)

"""

def remove_duplicates_sorted(nums: list[int]) -> int:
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
        nums = [1, 1, 2, 3, 3, 4]
        result = remove_duplicates_sorted(nums)
        try:
            assert result == 4, f'Test 1: expected k={result}'
            assert nums[:result] == [1, 2, 3, 4], f'Test 1: got nums[:{result}]={nums[:result]}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        nums = [1]
        result = remove_duplicates_sorted(nums)
        try:
            assert result == 1, f'Test 2: expected k={result}'
            assert nums[:result] == [1], f'Test 2: got nums[:{result}]={nums[:result]}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 3 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        nums = [1, 2, 3]
        result = remove_duplicates_sorted(nums)
        try:
            assert result == 3, f'Test 3: expected k={result}'
            assert nums[:result] == [1, 2, 3], f'Test 3: got nums[:{result}]={nums[:result]}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")