"""
Search in BST
Difficulty: Easy

Problem: Given the root of a BST and a value, return the subtree rooted at the node with that value. Return null if not found.

Example 1:
  Input:  root = [4,2,7,1,3] val = 2...
  Output: [2, 1, 3]

"""

def search_bst() -> Any:  # specify return type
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
        root = [4, 2, 7, 1, 3]
        val = 2
        result = search_bst(root, val)
        try:
            assert result == [2, 1, 3], f'Test 1: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        root = [4, 2, 7, 1, 3]
        val = 2
        result = search_bst(root, val)
        try:
            assert result == [2, 1, 3], f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")