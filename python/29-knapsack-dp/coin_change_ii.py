"""
Coin Change II
Difficulty: Medium

Problem: Return the number of combinations that make up the amount (unlimited coin supply).

Example 1:
  Input:  amount = 5 coins = [1, 2, 5]...
  Output: 4

Time: O(amount × n), Space: O(amount)

Explanation: 5, 2+2+1, 2+1+1+1, 1+1+1+1+1.

"""

def coin_change_ii(s: str, t: str) -> Any:  # specify return type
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
        amount = 5
        coins = [1, 2, 5]
        result = coin_change_ii(amount, coins)
        try:
            assert result == 4, f'Test 1: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        amount = 5
        coins = [1, 2, 5]
        result = coin_change_ii(amount, coins)
        try:
            assert result == 4, f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")