"""
Network Delay Time
Difficulty: Medium

Problem: Given n nodes, edges [u,v,w], and a source k, return the minimum time for all nodes to receive a signal. Return -1 if not all nodes can receive it.

Example 1:
  Input:  times = [[2,1,1],[2,3,1],[3,4,1]] n = 4 k = 2...
  Output: 2

Time: O((V+E) log V), Space: O(V)

"""

def network_delay_time(s: str, t: str) -> Any:  # specify return type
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
        times = [[2, 1, 1], [2, 3, 1], [3, 4, 1]]
        n = 4
        k = 2
        result = network_delay_time(times, n, k)
        try:
            assert result == 2, f'Test 1: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        times = [[2, 1, 1], [2, 3, 1], [3, 4, 1]]
        n = 4
        k = 2
        result = network_delay_time(times, n, k)
        try:
            assert result == 2, f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")