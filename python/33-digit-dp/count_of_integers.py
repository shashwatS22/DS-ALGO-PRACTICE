"""
Count of Integers
Difficulty: Hard

Problem: Given two strings num1 and num2, and min_sum and max_sum, count integers in [num1, num2] whose digit sum is between min_sum and max_sum inclusive. Return mod 10^9+7.

Example 1:
  Input:  num1="1", num2="12" min_sum=1, max_sum=8...
  Output: 11

"""

def count_of_integers() -> Any:  # specify return type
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
        num1 = '1'
        num2 = '12'
        min_sum = 1
        max_sum = 8
        result = count_of_integers(num1, num2, min_sum, max_sum)
        try:
            assert result == 11, f'Test 1: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        num1 = '1'
        num2 = '12'
        min_sum = 1
        max_sum = 8
        result = count_of_integers(num1, num2, min_sum, max_sum)
        try:
            assert result == 11, f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")