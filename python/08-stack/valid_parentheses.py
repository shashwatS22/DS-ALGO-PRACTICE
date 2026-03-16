"""
Valid Parentheses
Difficulty: Easy

Problem: Given a string containing only '(', ')', '{', '}', '[', ']', return true if the input string is valid (brackets are correctly matched and nested).

Example 1:
  Input:  s = "()[]{}"...
  Output: true

Example 2:
  Input:  s = "([)]"...
  Output: false

Time: O(n), Space: O(n)

"""

def valid_parentheses(s: str, t: str) -> Any:  # specify return type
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
        s = '()[]{}'
        result = valid_parentheses(s)
        try:
            assert result == True, f'Test 1: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 2:
        pass  # skip in quick mode
    else:
        tests_run += 1
        s = '([)]'
        result = valid_parentheses(s)
        try:
            assert result == False, f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 3 > 2:
        pass  # skip in quick mode
    else:
        tests_run += 1
        s = '()[]{}'
        result = valid_parentheses(s)
        try:
            assert result == True, f'Test 3: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 4 > 2:
        pass  # skip in quick mode
    else:
        tests_run += 1
        s = '([)]'
        result = valid_parentheses(s)
        try:
            assert result == False, f'Test 4: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")