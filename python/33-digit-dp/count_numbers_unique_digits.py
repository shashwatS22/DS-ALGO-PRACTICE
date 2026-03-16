"""
Count Numbers with Unique Digits
Difficulty: Medium

Problem: Given n, return the count of numbers x where 0 ≤ x < 10^n with all unique digits.

Example 1:
  Input:  n = 2...
  Output: 91

"""

def count_numbers_unique_digits() -> Any:  # specify return type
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
        n = 2
        result = count_numbers_unique_digits(n)
        try:
            assert result == 91, f'Test 1: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        n = 2
        result = count_numbers_unique_digits(n)
        try:
            assert result == 91, f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")