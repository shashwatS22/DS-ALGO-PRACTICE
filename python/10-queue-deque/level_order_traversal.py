"""
Binary Tree Level Order Traversal
Difficulty: Easy

Problem: Given the root of a binary tree, return the level-order traversal as a list of lists.

Example 1:
  Input:  root = [3, 9, 20, null, null, 15, 7]...
  Output: [[3], [9, 20], [15, 7]]

Time: O(n), Space: O(n)

"""

def level_order_traversal() -> Any:  # specify return type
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
        result = level_order_traversal(root)
        try:
            assert result == [[3], [9, 20], [15, 7]], f'Test 1: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        root = [3, 9, 20, null, null, 15, 7]
        result = level_order_traversal(root)
        try:
            assert result == [[3], [9, 20], [15, 7]], f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")