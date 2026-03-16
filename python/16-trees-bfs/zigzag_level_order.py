"""
Binary Tree Zigzag Level Order
Difficulty: Medium

Problem: Return level-order traversal alternating left-to-right and right-to-left at each level.

Example 1:
  Input:  root = [3, 9, 20, null, null, 15, 7]...
  Output: [[3], [20, 9], [15, 7]]

"""

def zigzag_level_order() -> Any:  # specify return type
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
        result = zigzag_level_order(root)
        try:
            assert result == [[3], [20, 9], [15, 7]], f'Test 1: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        root = [3, 9, 20, null, null, 15, 7]
        result = zigzag_level_order(root)
        try:
            assert result == [[3], [20, 9], [15, 7]], f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")