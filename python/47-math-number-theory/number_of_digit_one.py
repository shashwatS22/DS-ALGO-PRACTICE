"""
Number of Digit One
Difficulty: Hard

Problem: Count the total number of digit 1 appearing in all non-negative integers ≤ n.

Example 1:
  Input:  n = 13...
  Output: 6

Explanation: 1, 10, 11, 12, 13 contain 1s. Count: 1+1+2+1+1=6.

"""

def number_of_digit_one() -> Any:  # specify return type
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
        n = 13
        result = number_of_digit_one(n)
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
        n = 13
        result = number_of_digit_one(n)
        try:
            assert result == 6, f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")