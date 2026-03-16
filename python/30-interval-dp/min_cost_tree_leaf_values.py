"""
Minimum Cost Tree From Leaf Values
Difficulty: Medium

Problem: Given an array, build a binary tree where leaf nodes are the array values. Each non-leaf node's value = product of its two largest leaves in its subtrees. Minimize the sum of all non-leaf values.

Example 1:
  Input:  arr = [6, 2, 4]...
  Output: 32

Explanation: Tree: 6×4=24 (root), 2×4=8 → 24+8=32.

"""

def min_cost_tree_leaf_values() -> Any:  # specify return type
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
        arr = [6, 2, 4]
        result = min_cost_tree_leaf_values(arr)
        try:
            assert result == 32, f'Test 1: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        arr = [6, 2, 4]
        result = min_cost_tree_leaf_values(arr)
        try:
            assert result == 32, f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")