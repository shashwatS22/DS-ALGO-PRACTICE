"""
Critical Connections in Network
Difficulty: Hard

Problem: Given n servers and connections, find all critical connections (bridges) whose removal disconnects the network.

Example 1:
  Input:  n = 4 connections = [[0,1],[1,2],[2,0],[1,3]]...
  Output: [[1,3]]

Time: O(V+E), Space: O(V)

"""

def critical_connections(s: str, t: str) -> Any:  # specify return type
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
        connections = [[0, 1], [1, 2], [2, 0], [1, 3]]
        result = critical_connections(n, connections)
        try:
            assert result == [[1, 3]], f'Test 1: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        n = 4
        connections = [[0, 1], [1, 2], [2, 0], [1, 3]]
        result = critical_connections(n, connections)
        try:
            assert result == [[1, 3]], f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")