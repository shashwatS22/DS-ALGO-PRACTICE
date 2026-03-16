"""
Sudoku Solver
Difficulty: Hard

Problem: Solve the Sudoku puzzle by filling empty cells ('.').

Example 1:
  Input:  board = [   ["5","3",".",".","7",".",".",".","."],   ["6",".",".","1","9","5","....
  Output: Solved board (filled in place)

Time: O(9^81), Space: O(81)

"""

def sudoku_solver() -> Any:  # specify return type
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
        result = sudoku_solver(board)
        try:
            assert result == 'Solved board (filled in place)', f'Test 1: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        board = [
        result = sudoku_solver(board)
        try:
            assert result == 'Solved board (filled in place)', f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")