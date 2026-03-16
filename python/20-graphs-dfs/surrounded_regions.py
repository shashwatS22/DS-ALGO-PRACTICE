"""
Surrounded Regions
Difficulty: Medium

Problem: Given a board of 'X' and 'O', capture all regions of 'O' surrounded by 'X' (4-directional). 'O's on or connected to border are not captured.

Example 1:
  Input:  board = [   ["X","X","X","X"],   ["X","O","O","X"],   ["X","X","O","X"],   ["X",...
  Output: [   ["X","X","X","X"],   ["X","X","X","X"],   ["X","X","X","X"],   ["X","O","X",

Time: O(mn), Space: O(mn)

"""

def surrounded_regions() -> Any:  # specify return type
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
        board = [
        result = surrounded_regions(board)
        try:
            assert result == [['X', 'X', 'X', 'X'], ['X', 'X', 'X', 'X'], ['X', 'X', 'X', 'X'], ['X', 'O', 'X', 'X']], f'Test 1: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        board = [
        result = surrounded_regions(board)
        try:
            assert result == [['X', 'X', 'X', 'X'], ['X', 'X', 'X', 'X'], ['X', 'X', 'X', 'X'], ['X', 'O', 'X', 'X']], f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")