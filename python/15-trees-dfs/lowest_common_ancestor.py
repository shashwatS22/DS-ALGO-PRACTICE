"""
Lowest Common Ancestor
Difficulty: Medium

Problem: Given a binary tree and two nodes p and q, find their lowest common ancestor.

Example 1:
  Input:  root = [3,5,1,6,2,0,8,null,null,7,4] p = 5, q = 1...
  Output: 3

Example 2:
  Input:  p = 5, q = 4...
  Output: 5

"""

def lowest_common_ancestor() -> Any:  # specify return type
    pass


if __name__ == "__main__":
    import sys
    quick = "--full" not in sys.argv
    passed = 0
    tests_run = 0
    if quick and 1 > 2:
        pass  # skip in quick mode
    else:
        tests_run += 1
        root = [3,5,1,6,2,0,8,null,null,7,4]
        p = 5
        q = 1
        result = lowest_common_ancestor(root, p, q)
        try:
            assert result == 3, f'Test 1: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 2:
        pass  # skip in quick mode
    else:
        tests_run += 1
        p = 5
        q = 4
        result = lowest_common_ancestor(p, q)
        try:
            assert result == 5, f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 3 > 2:
        pass  # skip in quick mode
    else:
        tests_run += 1
        root = [3,5,1,6,2,0,8,null,null,7,4]
        p = 5
        q = 1
        result = lowest_common_ancestor(root, p, q)
        try:
            assert result == 3, f'Test 3: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 4 > 2:
        pass  # skip in quick mode
    else:
        tests_run += 1
        p = 5
        q = 4
        result = lowest_common_ancestor(p, q)
        try:
            assert result == 5, f'Test 4: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")