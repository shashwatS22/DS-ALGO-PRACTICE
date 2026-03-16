"""
Factorial Trailing Zeroes
Difficulty: Medium

Problem: Return the number of trailing zeroes in n!

Example 1:
  Input:  n = 25...
  Output: 6

Explanation: Count factors of 5: 5+1=6 (25 contributes 2).

"""

def factorial_trailing_zeroes() -> Any:  # specify return type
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
        n = 25
        result = factorial_trailing_zeroes(n)
        try:
            assert result == 6, f'Test 1: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        n = 25
        result = factorial_trailing_zeroes(n)
        try:
            assert result == 6, f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")