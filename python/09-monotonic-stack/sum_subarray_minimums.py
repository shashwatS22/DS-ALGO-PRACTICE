"""
Sum of Subarray Minimums
Difficulty: Hard

Problem: Given an array, find the sum of min(b) over every subarray b. Return the answer modulo 10^9+7.

Example 1:
  Input:  arr = [3, 1, 2, 4]...
  Output: 17

Time: O(n), Space: O(n)

Explanation: Subarrays and their minimums: [3]=3, [1]=1, [2]=2, [4]=4, [3,1]=1, [1,2]=1, [2,4]=2, [3,1,2]=1, [1,2,4]=1, [3,1,2,4]=1. Sum = 17.

"""

def sum_subarray_minimums() -> Any:  # specify return type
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
        arr = [3, 1, 2, 4]
        result = sum_subarray_minimums(arr)
        try:
            assert result == 17, f'Test 1: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        arr = [3, 1, 2, 4]
        result = sum_subarray_minimums(arr)
        try:
            assert result == 17, f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")