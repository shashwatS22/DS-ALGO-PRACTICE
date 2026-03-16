"""
Validate Binary Search Tree
Difficulty: Medium

Problem: Given the root of a binary tree, determine if it is a valid BST.

Example 1:
  Input:  root = [5, 1, 4, null, null, 3, 6]...
  Output: false

Explanation: Node 4 has right child 3 which is less than 4.

"""

def validate_bst(s: str, t: str) -> Any:  # specify return type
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
        root = [5, 1, 4, null, null, 3, 6]
        result = validate_bst(root)
        try:
            assert result == False, f'Test 1: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        root = [5, 1, 4, null, null, 3, 6]
        result = validate_bst(root)
        try:
            assert result == False, f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")