"""
Redundant Connection
Difficulty: Medium

Problem: In a tree with one extra edge, find the edge that forms the cycle. Return the last such edge in the input.

Example 1:
  Input:  edges = [[1,2],[1,3],[2,3]]...
  Output: [2,3]

Time: O(n), Space: O(n)

"""

def redundant_connection() -> Any:  # specify return type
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
        edges = [[1, 2], [1, 3], [2, 3]]
        result = redundant_connection(edges)
        try:
            assert result == [2, 3], f'Test 1: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        edges = [[1, 2], [1, 3], [2, 3]]
        result = redundant_connection(edges)
        try:
            assert result == [2, 3], f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")