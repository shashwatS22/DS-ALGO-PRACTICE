"""
Flood Fill
Difficulty: Easy

Problem: Starting at (sr, sc), perform a flood fill — change all connected cells with the same color to newColor.

Example 1:
  Input:  image = [[1,1,1],[1,1,0],[1,0,1]] sr = 1, sc = 1, newColor = 2...
  Output: [[2,2,2],[2,2,0],[2,0,1]]

Time: O(mn), Space: O(mn)

"""

def flood_fill() -> Any:  # specify return type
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
        image = [[1, 1, 1], [1, 1, 0], [1, 0, 1]]
        sr = 1
        sc = 1
        newColor = 2
        result = flood_fill(image, sr, sc, newColor)
        try:
            assert result == [[2, 2, 2], [2, 2, 0], [2, 0, 1]], f'Test 1: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        image = [[1, 1, 1], [1, 1, 0], [1, 0, 1]]
        sr = 1
        sc = 1
        newColor = 2
        result = flood_fill(image, sr, sc, newColor)
        try:
            assert result == [[2, 2, 2], [2, 2, 0], [2, 0, 1]], f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")