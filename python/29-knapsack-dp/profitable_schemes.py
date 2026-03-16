"""
Profitable Schemes
Difficulty: Hard

Problem: n members, at most minProfit profit needed. Each crime requires members and gives profit. Count schemes with at least minProfit total profit. Return mod 10^9+7.

Example 1:
  Input:  n=5, minProfit=3 group=[2,2], profit=[2,3]...
  Output: 2

"""

def profitable_schemes() -> Any:  # specify return type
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
        n = 5
        minProfit = 3
        group = [2, 2]
        profit = [2, 3]
        result = profitable_schemes(n, minProfit, group, profit)
        try:
            assert result == 2, f'Test 1: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        n = 5
        minProfit = 3
        group = [2, 2]
        profit = [2, 3]
        result = profitable_schemes(n, minProfit, group, profit)
        try:
            assert result == 2, f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")