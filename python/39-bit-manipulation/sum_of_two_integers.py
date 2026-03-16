"""
Sum of Two Integers
Difficulty: Medium

Problem: Calculate the sum of two integers without using + or -.

Example 1:
  Input:  a = 1, b = 2...
  Output: 3

"""

def sum_of_two_integers() -> Any:  # specify return type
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
        a = 1
        b = 2
        result = sum_of_two_integers(a, b)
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
        a = 1
        b = 2
        result = sum_of_two_integers(a, b)
        try:
            assert result == 3, f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")