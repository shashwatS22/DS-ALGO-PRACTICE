"""
House Robber III
Difficulty: Medium

Problem: Rob houses arranged in a binary tree. You cannot rob two directly linked nodes. Return the maximum amount.

Example 1:
  Input:  root = [3,2,3,null,3,null,1]...
  Output: 7

Explanation: Rob nodes 3 (root), 3 (left-right), 1 (right-right): 3+3+1=7.

"""

def house_robber_iii() -> Any:  # specify return type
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
        root = [3,2,3,null,3,null,1]
        result = house_robber_iii(root)
        try:
            assert result == 7, f'Test 1: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        root = [3,2,3,null,3,null,1]
        result = house_robber_iii(root)
        try:
            assert result == 7, f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")