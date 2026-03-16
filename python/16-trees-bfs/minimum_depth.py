"""
Minimum Depth of Binary Tree
Difficulty: Easy

Problem: Return the minimum depth — the number of nodes along the shortest path from root to the nearest leaf.

Example 1:
  Input:  root = [3, 9, 20, null, null, 15, 7]...
  Output: 2

"""

def minimum_depth() -> Any:  # specify return type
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
        root = [3, 9, 20, null, null, 15, 7]
        result = minimum_depth(root)
        try:
            assert result == 2, f'Test 1: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        root = [3, 9, 20, null, null, 15, 7]
        result = minimum_depth(root)
        try:
            assert result == 2, f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")