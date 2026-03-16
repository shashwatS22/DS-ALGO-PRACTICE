"""
Minimum Number of K Consecutive Bit Flips
Difficulty: Hard

Problem: Given a binary array and k, in each move you choose k consecutive elements and flip them all. Return the minimum number of flips to make all values 1, or -1 if impossible.

Example 1:
  Input:  nums = [0, 0, 0, 1, 0, 1, 1, 0] k = 3...
  Output: 3

Time: O(n), Space: O(1)

"""

def min_k_consecutive_bit_flips(nums: list[int]) -> Any:  # specify return type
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
        nums = [0, 0, 0, 1, 0, 1, 1, 0]
        k = 3
        result = min_k_consecutive_bit_flips(nums, k)
        try:
            assert result == 3, f'Test 1: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        nums = [0, 0, 0, 1, 0, 1, 1, 0]
        k = 3
        result = min_k_consecutive_bit_flips(nums, k)
        try:
            assert result == 3, f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")