"""
Non-overlapping Intervals
Difficulty: Medium

Problem: Return the minimum number of intervals to remove so the rest don't overlap.

Example 1:
  Input:  intervals = [[1,2],[2,3],[3,4],[1,3]]...
  Output: 1

Time: O(n log n), Space: O(1)

"""

def non_overlapping_intervals(s: str, t: str) -> Any:  # specify return type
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
        intervals = [[1, 2], [2, 3], [3, 4], [1, 3]]
        result = non_overlapping_intervals(intervals)
        try:
            assert result == 1, f'Test 1: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        intervals = [[1, 2], [2, 3], [3, 4], [1, 3]]
        result = non_overlapping_intervals(intervals)
        try:
            assert result == 1, f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")