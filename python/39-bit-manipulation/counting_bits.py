"""
Counting Bits
Difficulty: Easy

Problem: Return an array ans of length n+1 where ans[i] = number of 1 bits in i.

Example 1:
  Input:  n = 5...
  Output: [0, 1, 1, 2, 1, 2]

Time: O(n), Space: O(1)

"""

def counting_bits() -> Any:  # specify return type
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
        n = 5
        result = counting_bits(n)
        try:
            assert result == [0, 1, 1, 2, 1, 2], f'Test 1: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        n = 5
        result = counting_bits(n)
        try:
            assert result == [0, 1, 1, 2, 1, 2], f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")