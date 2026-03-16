"""
Minimum Cost to Reach Destination in Time
Difficulty: Hard

Problem: n cities, edges [u,v,time], maxTime. Each city has a fee. Find minimum fee path from 0 to n-1 within maxTime.

Example 1:
  Input:  maxTime=30, edges=[[0,1,10],[1,2,10],[2,5,10],[0,3,1],[3,4,10],[4,5,15]] passing...
  Output: 11

"""

def min_cost_reach_destination_time(s: str, t: str) -> Any:  # specify return type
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
        maxTime = 30
        edges = [[0, 1, 10], [1, 2, 10], [2, 5, 10], [0, 3, 1], [3, 4, 10], [4, 5, 15]]
        passingFees = [5, 1, 2, 20, 20, 3]
        result = min_cost_reach_destination_time(maxTime, edges, passingFees)
        try:
            assert result == 11, f'Test 1: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        maxTime = 30
        edges = [[0, 1, 10], [1, 2, 10], [2, 5, 10], [0, 3, 1], [3, 4, 10], [4, 5, 15]]
        passingFees = [5, 1, 2, 20, 20, 3]
        result = min_cost_reach_destination_time(maxTime, edges, passingFees)
        try:
            assert result == 11, f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")