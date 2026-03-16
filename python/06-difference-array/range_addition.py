"""
Range Addition
Difficulty: Medium

Problem: Given length n and a list of operations [startIndex, endIndex, inc], apply all increments and return the final array.

Example 1:
  Input:  n = 5 updates = [[1,3,2],[2,4,3],[0,2,-2]]...
  Output: [-2, 0, 3, 5, 3]

Time: O(m+n), Space: O(n)

"""

def range_addition(s: str, t: str) -> Any:  # specify return type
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
        n = 5
        updates = [[1, 3, 2], [2, 4, 3], [0, 2, -2]]
        result = range_addition(n, updates)
        try:
            assert result == [-2, 0, 3, 5, 3], f'Test 1: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        n = 5
        updates = [[1, 3, 2], [2, 4, 3], [0, 2, -2]]
        result = range_addition(n, updates)
        try:
            assert result == [-2, 0, 3, 5, 3], f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")