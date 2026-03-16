"""
Maximum XOR of Two Numbers (XOR Trie)
Difficulty: Hard

Problem: Given an integer array, find the maximum result of nums[i] XOR nums[j] where i ≠ j.

Example 1:
  Input:  nums = [3, 10, 5, 25, 2, 8]...
  Output: 28

Explanation: 5 XOR 25 = 28.

"""

def maximum_xor(nums: list[int]) -> Any:  # specify return type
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
        nums = [3, 10, 5, 25, 2, 8]
        result = maximum_xor(nums)
        try:
            assert result == 28, f'Test 1: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        nums = [3, 10, 5, 25, 2, 8]
        result = maximum_xor(nums)
        try:
            assert result == 28, f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")