"""
Basic Calculator (with parentheses)
Difficulty: Hard

Problem: Implement a calculator to evaluate a string expression with +, -, and parentheses.

Example 1:
  Input:  s = "(1+(4+5+2)-3)+(6+8)"...
  Output: 23

Time: O(n), Space: O(n)

"""

def basic_calculator() -> Any:  # specify return type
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
        s = '(1+(4+5+2)-3)+(6+8)'
        result = basic_calculator(s)
        try:
            assert result == 23, f'Test 1: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        s = '(1+(4+5+2)-3)+(6+8)'
        result = basic_calculator(s)
        try:
            assert result == 23, f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")