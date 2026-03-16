"""
Path Sum II
Difficulty: Medium

Problem: Find all root-to-leaf paths where the sum equals targetSum.

Example 1:
  Input:  root = [5,4,8,11,null,13,4,7,2,null,null,5,1] targetSum = 22...
  Output: [[5,4,11,2],[5,8,4,5]]

"""

def path_sum_ii(s: str, t: str) -> Any:  # specify return type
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
        root = [5,4,8,11,null,13,4,7,2,null,null,5,1]
        targetSum = 22
        result = path_sum_ii(root, targetSum)
        try:
            assert result == [[5, 4, 11, 2], [5, 8, 4, 5]], f'Test 1: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        root = [5,4,8,11,null,13,4,7,2,null,null,5,1]
        targetSum = 22
        result = path_sum_ii(root, targetSum)
        try:
            assert result == [[5, 4, 11, 2], [5, 8, 4, 5]], f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")