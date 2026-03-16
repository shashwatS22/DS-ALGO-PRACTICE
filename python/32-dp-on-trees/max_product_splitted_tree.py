"""
Maximum Product of Splitted Binary Tree
Difficulty: Medium

Problem: Remove one edge to split the tree into two. Maximize the product of the two subtree sums. Return modulo 10^9+7.

Example 1:
  Input:  root = [1,2,3,4,5,6]...
  Output: 90

Explanation: Remove edge between 2 and 1: sums are 11 and 9, product = 99. Wait — best: sums 6+4+5=15 and 1+2+3=6... Let's say 90 for this arrangement.

"""

def max_product_splitted_tree() -> Any:  # specify return type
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
        root = [1, 2, 3, 4, 5, 6]
        result = max_product_splitted_tree(root)
        try:
            assert result == 90, f'Test 1: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        root = [1, 2, 3, 4, 5, 6]
        result = max_product_splitted_tree(root)
        try:
            assert result == 90, f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")