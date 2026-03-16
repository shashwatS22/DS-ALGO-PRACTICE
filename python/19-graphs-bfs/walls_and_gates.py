"""
Walls and Gates
Difficulty: Medium

Problem: Fill each empty room (INF) with the distance to its nearest gate (0). Walls are -1. Multi-source BFS from all gates simultaneously.

Example 1:
  Input:  rooms = [   [INF, -1,   0, INF],   [INF, INF, INF,  -1],   [INF,  -1, INF,  -1],...
  Output: [   [3,  -1,  0,  1],   [2,   2,  1, -1],   [1,  -1,  2, -1],   [0,  -1,  3,  4]

Time: O(mn), Space: O(mn)

"""

def walls_and_gates() -> Any:  # specify return type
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
        rooms = [
        result = walls_and_gates(rooms)
        try:
            assert result == [[3, -1, 0, 1], [2, 2, 1, -1], [1, -1, 2, -1], [0, -1, 3, 4]], f'Test 1: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        rooms = [
        result = walls_and_gates(rooms)
        try:
            assert result == [[3, -1, 0, 1], [2, 2, 1, -1], [1, -1, 2, -1], [0, -1, 3, 4]], f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")