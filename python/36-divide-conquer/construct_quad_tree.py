"""
Construct Quad Tree
Difficulty: Medium

Problem: Build a quad tree from an n×n binary grid by recursively dividing it. A leaf node represents a uniform region.

Example 1:
  Input:  grid = [[0,1],[1,0]]...
  Output: [[0,1],[1,0],[1,1],[1,1],[1,0]]

"""

def construct_quad_tree() -> Any:  # specify return type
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
        grid = [[0, 1], [1, 0]]
        result = construct_quad_tree(grid)
        try:
            assert result == [[0, 1], [1, 0], [1, 1], [1, 1], [1, 0]], f'Test 1: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        grid = [[0, 1], [1, 0]]
        result = construct_quad_tree(grid)
        try:
            assert result == [[0, 1], [1, 0], [1, 1], [1, 1], [1, 0]], f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")