"""
Strange Printer
Difficulty: Hard

Problem: A printer can print a sequence of the same character each turn, overwriting the previous characters. Return the minimum number of turns to print the string.

Example 1:
  Input:  s = "aaabbb"...
  Output: 2

Example 2:
  Input:  s = "aba"...
  Output: 2

"""

def strange_printer() -> Any:  # specify return type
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
        s = 'aaabbb'
        result = strange_printer(s)
        try:
            assert result == 2, f'Test 1: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 2:
        pass  # skip in quick mode
    else:
        tests_run += 1
        s = 'aba'
        result = strange_printer(s)
        try:
            assert result == 2, f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 3 > 2:
        pass  # skip in quick mode
    else:
        tests_run += 1
        s = 'aaabbb'
        result = strange_printer(s)
        try:
            assert result == 2, f'Test 3: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 4 > 2:
        pass  # skip in quick mode
    else:
        tests_run += 1
        s = 'aba'
        result = strange_printer(s)
        try:
            assert result == 2, f'Test 4: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")