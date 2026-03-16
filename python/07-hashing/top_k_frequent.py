"""
Top K Frequent Elements
Difficulty: Medium

Problem: Given an integer array and k, return the k most frequent elements.

Example 1:
  Input:  nums = [1, 1, 1, 2, 2, 3] k = 2...
  Output: [1, 2]

Time: O(n log k), Space: O(n)

"""

def top_k_frequent(nums: list[int]) -> Any:  # specify return type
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
        nums = [1, 1, 1, 2, 2, 3]
        k = 2
        result = top_k_frequent(nums, k)
        try:
            assert result == [1, 2], f'Test 1: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        nums = [1, 1, 1, 2, 2, 3]
        k = 2
        result = top_k_frequent(nums, k)
        try:
            assert result == [1, 2], f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")