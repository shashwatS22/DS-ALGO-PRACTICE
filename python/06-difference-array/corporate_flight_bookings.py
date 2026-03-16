"""
Corporate Flight Bookings
Difficulty: Medium

Problem: n flights. bookings[i] = [first, last, seats] means seats are booked for all flights from first to last. Return the total bookings for each flight.

Example 1:
  Input:  bookings = [[1,2,10],[2,3,20],[2,5,25]] n = 5...
  Output: [10, 55, 45, 25, 25]

Time: O(n), Space: O(n)

"""

def corporate_flight_bookings() -> Any:  # specify return type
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
        bookings = [[1, 2, 10], [2, 3, 20], [2, 5, 25]]
        n = 5
        result = corporate_flight_bookings(bookings, n)
        try:
            assert result == [10, 55, 45, 25, 25], f'Test 1: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        bookings = [[1, 2, 10], [2, 3, 20], [2, 5, 25]]
        n = 5
        result = corporate_flight_bookings(bookings, n)
        try:
            assert result == [10, 55, 45, 25, 25], f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")