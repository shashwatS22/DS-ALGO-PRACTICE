"""
Number of 1 Bits
Difficulty: Easy

Problem: Return the number of set bits in an unsigned integer.

Example 1:
  Input:  n = 11  (binary: 1011)...
  Output: 3

Time: O(1), Space: O(1)

"""

def number_of_1_bits() -> Any:  # specify return type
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
        n = 11  (binary: 1011)
        result = number_of_1_bits(n)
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
        n = 11  (binary: 1011)
        result = number_of_1_bits(n)
        try:
            assert result == 3, f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")