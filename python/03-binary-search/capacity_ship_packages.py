"""
Capacity To Ship Packages
Difficulty: Medium

Problem: Given package weights and days, find the minimum ship capacity so all packages ship within given days (maintaining order).

Example 1:
  Input:  weights = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10] days = 5...
  Output: 15

Time: O(n log range), Space: O(1)

"""

def capacity_ship_packages(s: str, t: str) -> Any:  # specify return type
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
        weights = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
        days = 5
        result = capacity_ship_packages(weights, days)
        try:
            assert result == 15, f'Test 1: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        weights = [1]
        days = 1
        result = capacity_ship_packages(weights, days)
        try:
            assert result == 1, f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 3 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        weights = [1, 2, 3]
        days = 3
        result = capacity_ship_packages(weights, days)
        try:
            assert result == 3, f'Test 3: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")