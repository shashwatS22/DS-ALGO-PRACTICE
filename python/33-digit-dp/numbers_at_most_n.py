"""
Numbers At Most N Given Digit Set
Difficulty: Hard

Problem: Given a sorted array of digits (1–9) and n, return how many positive integers (using only those digits) are ≤ n.

Example 1:
  Input:  digits = ["1","3","5","7"] n = 100...
  Output: 20

"""

def numbers_at_most_n(s: str, t: str) -> Any:  # specify return type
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
        digits = ['1', '3', '5', '7']
        n = 100
        result = numbers_at_most_n(digits, n)
        try:
            assert result == 20, f'Test 1: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        digits = ['1', '3', '5', '7']
        n = 100
        result = numbers_at_most_n(digits, n)
        try:
            assert result == 20, f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")