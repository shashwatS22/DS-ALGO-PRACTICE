"""
Find Median from Data Stream
Difficulty: Hard



Example 1:
  Input:  ["MedianFinder","addNum","addNum","findMedian","addNum","findMedian"] [[],[1],[2...
  Output: [null, null, null, 1.5, null, 2.0]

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
            assert result == '[null, null, null, 1.5, null, 2.0]', f'Test 1: got {result}'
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