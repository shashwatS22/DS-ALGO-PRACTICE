"""
Largest Rectangle in Histogram
Difficulty: Hard

Problem: Given an array of bar heights, find the area of the largest rectangle that can be formed within the histogram.

Example 1:
  Input:  heights = [2, 1, 5, 6, 2, 3]...
  Output: 10

Time: O(n), Space: O(n)

Explanation: Rectangle of height 5 and width 2 (bars at index 2 and 3).

"""

def largest_rectangle_histogram(s: str, t: str) -> Any:  # specify return type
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
        heights = [2, 1, 5, 6, 2, 3]
        result = largest_rectangle_histogram(heights)
        try:
            assert result == 10, f'Test 1: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        heights = [2, 1, 5, 6, 2, 3]
        result = largest_rectangle_histogram(heights)
        try:
            assert result == 10, f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")