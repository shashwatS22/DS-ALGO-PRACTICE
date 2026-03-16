"""
Invert Binary Tree
Difficulty: Easy

Problem: Given the root, invert the binary tree (mirror it).

Example 1:
  Input:  root = [4, 2, 7, 1, 3, 6, 9]...
  Output: [4, 7, 2, 9, 6, 3, 1]

"""

def invert_binary_tree() -> Any:  # specify return type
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
        root = [4, 2, 7, 1, 3, 6, 9]
        result = invert_binary_tree(root)
        try:
            assert result == [4, 7, 2, 9, 6, 3, 1], f'Test 1: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        root = [4, 2, 7, 1, 3, 6, 9]
        result = invert_binary_tree(root)
        try:
            assert result == [4, 7, 2, 9, 6, 3, 1], f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")