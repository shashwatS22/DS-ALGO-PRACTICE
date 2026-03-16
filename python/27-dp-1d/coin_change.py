"""
Coin Change
Difficulty: Medium

Problem: Given coin denominations and an amount, return the fewest number of coins to make that amount. Return -1 if impossible.

Example 1:
  Input:  coins = [1, 5, 11] amount = 15...
  Output: 3

Time: O(amount × n), Space: O(amount)

Explanation: 11+1+1+1=4 coins? No: 5+5+5=3 coins.

"""

def coin_change(s: str, t: str) -> Any:  # specify return type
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
        coins = [1, 5, 11]
        amount = 15
        result = coin_change(coins, amount)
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
        coins = [1, 5, 11]
        amount = 15
        result = coin_change(coins, amount)
        try:
            assert result == 3, f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")