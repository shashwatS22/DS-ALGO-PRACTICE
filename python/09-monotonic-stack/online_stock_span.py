"""
Online Stock Span
Difficulty: Medium

Problem: Design a class that collects daily stock prices. For each day's price, return the span (consecutive days before today where the price was ≤ today's price, including today).

Example 1:
  Input:  ["StockSpanner","next","next","next","next","next","next","next"] [[],[100],[80]...
  Output: [null, 1, 1, 1, 2, 1, 4, 6]

Time: O(n), Space: O(n)

"""

def online_stock_span(s: str, t: str) -> Any:  # specify return type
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
        result = online_stock_span()
        try:
            assert result == '[null, 1, 1, 1, 2, 1, 4, 6]', f'Test 1: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        n = 1
        result = online_stock_span(n)
        try:
            assert result == 0, f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")