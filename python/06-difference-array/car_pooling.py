"""
Car Pooling
Difficulty: Medium

Problem: A car with capacity passengers. Given trips [numPassengers, from, to], return true if the car can pick up all passengers without exceeding capacity at any point.

Example 1:
  Input:  trips = [[2,1,5],[3,3,7]] capacity = 4...
  Output: false

Example 2:
  Input:  trips = [[2,1,5],[3,3,7]] capacity = 5...
  Output: true

Time: O(n), Space: O(max_pos)

"""

def car_pooling(s: str, t: str) -> Any:  # specify return type
    pass


if __name__ == "__main__":
    import sys
    quick = "--full" not in sys.argv
    passed = 0
    tests_run = 0
    if quick and 1 > 2:
        pass  # skip in quick mode
    else:
        tests_run += 1
        trips = [[2, 1, 5], [3, 3, 7]]
        capacity = 4
        result = car_pooling(trips, capacity)
        try:
            assert result == False, f'Test 1: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 2:
        pass  # skip in quick mode
    else:
        tests_run += 1
        trips = [[2, 1, 5], [3, 3, 7]]
        capacity = 5
        result = car_pooling(trips, capacity)
        try:
            assert result == True, f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 3 > 2:
        pass  # skip in quick mode
    else:
        tests_run += 1
        trips = [[2, 1, 5], [3, 3, 7]]
        capacity = 4
        result = car_pooling(trips, capacity)
        try:
            assert result == False, f'Test 3: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 4 > 2:
        pass  # skip in quick mode
    else:
        tests_run += 1
        trips = [[2, 1, 5], [3, 3, 7]]
        capacity = 5
        result = car_pooling(trips, capacity)
        try:
            assert result == True, f'Test 4: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")