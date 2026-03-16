"""
Pow(x, n)
Difficulty: Medium

Problem: Implement pow(x, n) which calculates x^n, including negative n.

Example 1:
  Input:  x = 2.0, n = 10...
  Output: 1024.0

Example 2:
  Input:  x = 2.1, n = 3...
  Output: 9.261

Time: O(log n), Space: O(log n)

"""

def pow_x_n() -> Any:  # specify return type
    pass


if __name__ == "__main__":
    import sys
    quick = "--full" not in sys.argv
    passed = 0
    tests_run = 0
    if quick and 1 > 2:
        pass  # skip in quick mode
    else:
        tests_run += 1
        x = 2.0
        n = 10
        result = pow_x_n(x, n)
        try:
            assert abs(result - 1024.0) < 1e-5, f'Test {i}: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 2:
        pass  # skip in quick mode
    else:
        tests_run += 1
        x = 2.1
        n = 3
        result = pow_x_n(x, n)
        try:
            assert abs(result - 9.261) < 1e-5, f'Test {i}: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 3 > 2:
        pass  # skip in quick mode
    else:
        tests_run += 1
        x = 2.0
        n = 10
        result = pow_x_n(x, n)
        try:
            assert abs(result - 1024.0) < 1e-5, f'Test {i}: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 4 > 2:
        pass  # skip in quick mode
    else:
        tests_run += 1
        x = 2.1
        n = 3
        result = pow_x_n(x, n)
        try:
            assert abs(result - 9.261) < 1e-5, f'Test {i}: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")