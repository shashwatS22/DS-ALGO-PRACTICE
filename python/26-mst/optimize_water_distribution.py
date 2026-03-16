"""
Optimize Water Distribution
Difficulty: Hard

Problem: n houses. Wells[i] = cost to build well at house i. Pipes[i] = [house1, house2, cost] to lay pipe. Connect all houses to water at minimum cost. (Add virtual node 0 for wells.)

Example 1:
  Input:  n=3, wells=[1,2,2], pipes=[[1,2,1],[2,3,1]]...
  Output: 3

Time: O(E log E), Space: O(V)

"""

def optimize_water_distribution() -> Any:  # specify return type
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
        n = 3
        wells = [1, 2, 2]
        pipes = [[1, 2, 1], [2, 3, 1]]
        result = optimize_water_distribution(n, wells, pipes)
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
        n = 3
        wells = [1, 2, 2]
        pipes = [[1, 2, 1], [2, 3, 1]]
        result = optimize_water_distribution(n, wells, pipes)
        try:
            assert result == 3, f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")