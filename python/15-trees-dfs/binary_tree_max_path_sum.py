"""
Binary Tree Maximum Path Sum
Difficulty: Hard

Problem: A path in a binary tree is any sequence of nodes with no repeated nodes. The path sum is the sum of node values. Return the maximum path sum.

Example 1:
  Input:  root = [-10, 9, 20, null, null, 15, 7]...
  Output: 42

Explanation: Path: 15→20→7, sum = 42.

"""

def binary_tree_max_path_sum() -> Any:  # specify return type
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
        root = [-10, 9, 20, null, null, 15, 7]
        result = binary_tree_max_path_sum(root)
        try:
            assert result == 42, f'Test 1: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        root = [-10, 9, 20, null, null, 15, 7]
        result = binary_tree_max_path_sum(root)
        try:
            assert result == 42, f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")