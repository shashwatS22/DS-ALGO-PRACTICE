"""
Cheapest Flights Within K Stops
Difficulty: Medium

Problem: n cities, flights [from,to,price]. Find cheapest price from src to dst with at most k stops. Return -1 if no route.

Example 1:
  Input:  n=4, flights=[[0,1,100],[1,2,100],[2,0,100],[1,3,600],[2,3,200]] src=0, dst=3, k...
  Output: 700

Time: O(KE), Space: O(V)

"""

def cheapest_flights_k_stops(s: str, t: str) -> Any:  # specify return type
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
        n = 4
        flights = [[0, 1, 100], [1, 2, 100], [2, 0, 100], [1, 3, 600], [2, 3, 200]]
        src = 0
        dst = 3
        k = 1
        result = cheapest_flights_k_stops(n, flights, src, dst, k)
        try:
            assert result == 700, f'Test 1: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        n = 3
        flights = [[0, 1, 100], [1, 2, 100], [0, 2, 500]]
        src = 0
        dst = 2
        k = 1
        result = cheapest_flights_k_stops(n, flights, src, dst, k)
        try:
            assert result == 200, f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")