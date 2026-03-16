"""
Diameter of Binary Tree
Difficulty: Easy

Problem: The diameter is the length of the longest path between any two nodes (may not pass through root). Return the number of edges.

Example 1:
  Input:  root = [1, 2, 3, 4, 5]...
  Output: 3

Explanation: Path is 4→2→1→3 or 5→2→1→3, length 3.

"""

def diameter_of_binary_tree() -> Any:  # specify return type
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
        root = [1, 2, 3, 4, 5]
        result = diameter_of_binary_tree(root)
        try:
            assert result == 3, f'Test 1: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        root = [1, 2, 3, 4, 5]
        result = diameter_of_binary_tree(root)
        try:
            assert result == 3, f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")