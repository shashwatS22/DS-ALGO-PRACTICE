"""
Basic Calculator II
Difficulty: Medium

Problem: Implement a basic calculator to evaluate a string expression with +, -, *, / (integer division). No parentheses.

Example 1:
  Input:  s = "3+2*2"...
  Output: 7

Example 2:
  Input:  s = " 3/2 "...
  Output: 1

Time: O(n), Space: O(n)

"""

def basic_calculator_ii() -> Any:  # specify return type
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
        s = '3+2*2'
        result = basic_calculator_ii(s)
        try:
            assert result == 7, f'Test 1: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 2:
        pass  # skip in quick mode
    else:
        tests_run += 1
        s = ' 3/2 '
        result = basic_calculator_ii(s)
        try:
            assert result == 1, f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 3 > 2:
        pass  # skip in quick mode
    else:
        tests_run += 1
        s = '3+2*2'
        result = basic_calculator_ii(s)
        try:
            assert result == 7, f'Test 3: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 4 > 2:
        pass  # skip in quick mode
    else:
        tests_run += 1
        s = ' 3/2 '
        result = basic_calculator_ii(s)
        try:
            assert result == 1, f'Test 4: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")