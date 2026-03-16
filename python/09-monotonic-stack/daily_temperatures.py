"""
Daily Temperatures
Difficulty: Medium

Problem: Given daily temperatures, return an array where answer[i] is the number of days until a warmer temperature. 0 if no future warmer day.

Example 1:
  Input:  temperatures = [73, 74, 75, 71, 69, 72, 76, 73]...
  Output: [1, 1, 4, 2, 1, 1, 0, 0]

Time: O(n), Space: O(n)

"""

def daily_temperatures(s: str, t: str) -> Any:  # specify return type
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
        temperatures = [73, 74, 75, 71, 69, 72, 76, 73]
        result = daily_temperatures(temperatures)
        try:
            assert result == [1, 1, 4, 2, 1, 1, 0, 0], f'Test 1: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        temperatures = [73, 74, 75, 71, 69, 72, 76, 73]
        result = daily_temperatures(temperatures)
        try:
            assert result == [1, 1, 4, 2, 1, 1, 0, 0], f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")