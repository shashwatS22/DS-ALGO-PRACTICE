"""
Trapping Rain Water
Difficulty: Hard

Problem: Given n non-negative integers representing an elevation map, compute how much water it can trap after raining.

Example 1:
  Input:  height = [0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]...
  Output: 6

Time: O(n), Space: O(1)

"""

def trapping_rain_water(height: list[int]) -> Any:  # specify return type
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
        height = [0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]
        result = trapping_rain_water(height)
        try:
            assert result == 6, f'Test 1: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        height = [1]
        result = trapping_rain_water(height)
        try:
            assert result == 0, f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 3 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        height = [1, 2, 1]
        result = trapping_rain_water(height)
        try:
            assert result == 0, f'Test 3: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")