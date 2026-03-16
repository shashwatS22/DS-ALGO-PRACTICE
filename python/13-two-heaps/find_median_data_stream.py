"""
Find Median from Data Stream
Difficulty: Hard

Problem: Design a data structure that supports addNum(num) and findMedian(). findMedian returns the median of all numbers added so far.

Example 1:
  Input:  addNum(1) → addNum(2) → findMedian() → addNum(3) → findMedian()...
  Output: 1.5, 2.0

Time: O(log n) per op, Space: O(n)

"""

def find_median_data_stream() -> Any:  # specify return type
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
        result = find_median_data_stream()
        try:
            assert result == (1.5, 2.0), f'Test 1: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        n = 1
        result = find_median_data_stream(n)
        try:
            assert result == 0, f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")