"""
Minimum Number of Arrows to Burst Balloons
Difficulty: Medium

Problem: Balloons are horizontal at y-axis. An arrow shot vertically at x bursts all balloons whose [xstart, xend] spans x. Return minimum arrows.

Example 1:
  Input:  points = [[10,16],[2,8],[1,6],[7,12]]...
  Output: 2

"""

def min_arrows_burst_balloons(s: str, t: str) -> Any:  # specify return type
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
        points = [[10, 16], [2, 8], [1, 6], [7, 12]]
        result = min_arrows_burst_balloons(points)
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
        points = [[10, 16], [2, 8], [1, 6], [7, 12]]
        result = min_arrows_burst_balloons(points)
        try:
            assert result == 2, f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")