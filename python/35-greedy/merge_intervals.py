"""
Merge Intervals
Difficulty: Medium

Problem: Given an array of intervals, merge all overlapping ones.

Example 1:
  Input:  intervals = [[1,3],[2,6],[8,10],[15,18]]...
  Output: [[1,6],[8,10],[15,18]]

Time: O(n log n), Space: O(n)

"""

def merge_intervals(s: str, t: str) -> Any:  # specify return type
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
        intervals = [[1, 3], [2, 6], [8, 10], [15, 18]]
        result = merge_intervals(intervals)
        try:
            assert result == [[1, 6], [8, 10], [15, 18]], f'Test 1: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        intervals = [[1, 3], [2, 6], [8, 10], [15, 18]]
        result = merge_intervals(intervals)
        try:
            assert result == [[1, 6], [8, 10], [15, 18]], f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")