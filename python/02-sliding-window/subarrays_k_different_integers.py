"""
Subarrays with K Different Integers
Difficulty: Hard

Problem: Given an integer array and k, return the number of good subarrays. A good subarray has exactly k different integers.

Example 1:
  Input:  nums = [1, 2, 1, 2, 3] k = 2...
  Output: 7

Time: O(n), Space: O(k)

"""

def subarrays_k_different_integers(nums: list[int]) -> Any:  # specify return type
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
        nums = [1, 2, 1, 2, 3]
        k = 2
        result = subarrays_k_different_integers(nums, k)
        try:
            assert result == 7, f'Test 1: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        nums = [1, 2, 1, 2, 3]
        k = 2
        result = subarrays_k_different_integers(nums, k)
        try:
            assert result == 7, f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")