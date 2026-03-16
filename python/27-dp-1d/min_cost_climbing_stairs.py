"""
Min Cost Climbing Stairs
Difficulty: Easy

Problem: Given cost[i] to step on stair i, you can start at step 0 or 1, and climb 1 or 2 steps. Find minimum cost to reach the top.

Example 1:
  Input:  cost = [10, 15, 20]...
  Output: 15

Time: O(n), Space: O(1)

"""

def min_cost_climbing_stairs(s: str, t: str) -> Any:  # specify return type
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
        cost = [10, 15, 20]
        result = min_cost_climbing_stairs(cost)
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
        cost = [10, 15, 20]
        result = min_cost_climbing_stairs(cost)
        try:
            assert result == 15, f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")