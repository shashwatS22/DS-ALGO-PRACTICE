"""
IPO (Maximize Capital)
Difficulty: Hard

Problem: You have w initial capital and can do at most k projects. Each project has a profit and required capital. Maximize your total capital.

Example 1:
  Input:  k = 2 w = 0 profits = [1, 2, 3] capital = [0, 1, 1]...
  Output: 4

Time: O(n log n), Space: O(n)

"""

def ipo(s: str, t: str) -> Any:  # specify return type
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
        k = 2
        w = 0
        profits = [1, 2, 3]
        capital = [0, 1, 1]
        result = ipo(k, w, profits, capital)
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
        k = 2
        w = 0
        profits = [1, 2, 3]
        capital = [0, 1, 1]
        result = ipo(k, w, profits, capital)
        try:
            assert result == 4, f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")