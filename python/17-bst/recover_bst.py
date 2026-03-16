"""
Recover Binary Search Tree
Difficulty: Hard

Problem: Two nodes in the BST are swapped by mistake. Recover the tree without changing its structure.

Example 1:
  Input:  root = [1, 3, null, null, 2]...
  Output: [3, 1, null, null, 2]

"""

def recover_bst() -> Any:  # specify return type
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
        root = [1, 3, null, null, 2]
        result = recover_bst(root)
        try:
            assert result == '[3, 1, null, null, 2]', f'Test 1: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        root = [1, 3, null, null, 2]
        result = recover_bst(root)
        try:
            assert result == '[3, 1, null, null, 2]', f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")