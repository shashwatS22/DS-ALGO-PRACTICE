"""
Super Pow
Difficulty: Medium

Problem: Compute a^b mod 1337 where b is given as an array of digits.

Example 1:
  Input:  a = 2, b = [1, 0]...
  Output: 1024

"""

def super_pow() -> Any:  # specify return type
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
        a = 2
        b = [1, 0]
        result = super_pow(a, b)
        try:
            assert result == 1024, f'Test 1: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        a = 2
        b = [1, 0]
        result = super_pow(a, b)
        try:
            assert result == 1024, f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")