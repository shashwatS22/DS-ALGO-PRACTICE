"""
Pacific Atlantic Water Flow
Difficulty: Medium

Problem: Water can flow to adjacent cells with equal or lower height. Find all cells from which water can flow to both the Pacific (top/left) and Atlantic (bottom/right) oceans.

Example 1:
  Input:  heights = [   [1,2,2,3,5],   [3,2,3,4,4],   [2,4,5,3,1],   [6,7,1,4,5],   [5,1,1...
  Output: [[0,4],[1,3],[1,4],[2,2],[3,0],[3,1],[4,0]]

Time: O(mn), Space: O(mn)

"""

def pacific_atlantic_water_flow(s: str, t: str) -> Any:  # specify return type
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
        heights = [
        result = pacific_atlantic_water_flow(heights)
        try:
            assert result == [[0, 4], [1, 3], [1, 4], [2, 2], [3, 0], [3, 1], [4, 0]], f'Test 1: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        heights = [
        result = pacific_atlantic_water_flow(heights)
        try:
            assert result == [[0, 4], [1, 3], [1, 4], [2, 2], [3, 0], [3, 1], [4, 0]], f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")