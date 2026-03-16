"""
Evaluate Reverse Polish Notation
Difficulty: Medium

Problem: Evaluate the value of an arithmetic expression in Reverse Polish Notation (postfix).

Example 1:
  Input:  tokens = ["2","1","+","3","*"]...
  Output: 9

Example 2:
  Input:  tokens = ["4","13","5","/","+"]...
  Output: 6

Time: O(n), Space: O(n)

Explanation: ((2 + 1) * 3) = 9

"""

def eval_rpn(s: str, t: str) -> Any:  # specify return type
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
        tokens = ['2', '1', '+', '3', '*']
        result = eval_rpn(tokens)
        try:
            assert result == 9, f'Test 1: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 2:
        pass  # skip in quick mode
    else:
        tests_run += 1
        tokens = ['4', '13', '5', '/', '+']
        result = eval_rpn(tokens)
        try:
            assert result == 6, f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 3 > 2:
        pass  # skip in quick mode
    else:
        tests_run += 1
        tokens = ['2', '1', '+', '3', '*']
        result = eval_rpn(tokens)
        try:
            assert result == 9, f'Test 3: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 4 > 2:
        pass  # skip in quick mode
    else:
        tests_run += 1
        tokens = ['4', '13', '5', '/', '+']
        result = eval_rpn(tokens)
        try:
            assert result == 6, f'Test 4: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")