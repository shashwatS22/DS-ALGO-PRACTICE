"""
Number of Islands
Difficulty: Medium

Problem: Given a 2D binary grid ('1'=land, '0'=water), count the number of islands.

Example 1:
  Input:  grid = [   ["1","1","1","1","0"],   ["1","1","0","1","0"],   ["1","1","0","0","0...
  Output: 1

Time: O(mn), Space: O(mn)

"""

def number_of_islands() -> Any:  # specify return type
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
        grid = [
        result = number_of_islands(grid)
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
        grid = [
        result = number_of_islands(grid)
        try:
            assert result == 1, f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")