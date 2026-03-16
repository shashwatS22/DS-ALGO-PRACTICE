"""
Container With Most Water
Difficulty: Medium

Problem: Given n vertical lines where line i has height height[i], find two lines that together with the x-axis forms a container that holds the most water.

Example 1:
  Input:  height = [1, 8, 6, 2, 5, 4, 8, 3, 7]...
  Output: 49

Time: O(n), Space: O(1)

Explanation: Lines at index 1 and 8 (heights 8 and 7), width = 7, min height = 7, area = 49.

"""

def container_with_most_water(height: list[int]) -> Any:  # specify return type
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
        height = [1, 8, 6, 2, 5, 4, 8, 3, 7]
        result = container_with_most_water(height)
        try:
            assert result == 49, f'Test 1: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        height = [1, 1]
        result = container_with_most_water(height)
        try:
            assert result == 1, f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 3 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        height = [1, 2, 1]
        result = container_with_most_water(height)
        try:
            assert result == 2, f'Test 3: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")