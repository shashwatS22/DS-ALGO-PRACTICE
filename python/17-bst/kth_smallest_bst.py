"""
Kth Smallest Element in BST
Difficulty: Medium

Problem: Given the root of a BST and k, return the kth smallest value.

Example 1:
  Input:  root = [3, 1, 4, null, 2] k = 1...
  Output: 1

"""

def kth_smallest_bst() -> Any:  # specify return type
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
        root = [3, 1, 4, null, 2]
        k = 1
        result = kth_smallest_bst(root, k)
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
        root = [3, 1, 4, null, 2]
        k = 1
        result = kth_smallest_bst(root, k)
        try:
            assert result == 1, f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")