"""
Game of Life
Difficulty: Medium

Problem: Apply one step of Conway's Game of Life: cells live/die based on their 8-neighbor count. Update in-place.

Example 1:
  Input:  board = [[0,1,0],[0,0,1],[1,1,1],[0,0,0]]...
  Output: [[0,0,0],[1,0,1],[0,1,1],[0,1,0]]

"""

def game_of_life() -> Any:  # specify return type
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
        board = [[0, 1, 0], [0, 0, 1], [1, 1, 1], [0, 0, 0]]
        result = game_of_life(board)
        try:
            assert result == [[0, 0, 0], [1, 0, 1], [0, 1, 1], [0, 1, 0]], f'Test 1: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        board = [[0, 1, 0], [0, 0, 1], [1, 1, 1], [0, 0, 0]]
        result = game_of_life(board)
        try:
            assert result == [[0, 0, 0], [1, 0, 1], [0, 1, 1], [0, 1, 0]], f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")