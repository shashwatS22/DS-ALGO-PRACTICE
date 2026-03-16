"""
Gas Station
Difficulty: Medium

Problem: n gas stations in a circle. gas[i] = gas at station i, cost[i] = gas to travel to next station. Find starting station index that lets you complete the circuit once. Return -1 if impossible.

Example 1:
  Input:  gas  = [1, 2, 3, 4, 5] cost = [3, 4, 5, 1, 2]...
  Output: 3

Time: O(n), Space: O(1)

"""

def gas_station(s: str, t: str) -> Any:  # specify return type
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
        gas = [1, 2, 3, 4, 5]
        cost = [3, 4, 5, 1, 2]
        result = gas_station(gas, cost)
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
        gas = [1, 2, 3, 4, 5]
        cost = [3, 4, 5, 1, 2]
        result = gas_station(gas, cost)
        try:
            assert result == 3, f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")