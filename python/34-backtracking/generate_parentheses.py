"""
Generate Parentheses
Difficulty: Medium

Problem: Given n pairs of parentheses, generate all valid combinations.

Example 1:
  Input:  n = 3...
  Output: ["((()))","(()())","(())()","()(())","()()()"]

Time: O(4ⁿ/√n), Space: O(n)

"""

def generate_parentheses() -> Any:  # specify return type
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
        n = 3
        result = generate_parentheses(n)
        try:
            assert result == ['((()))', '(()())', '(())()', '()(())', '()()()'], f'Test 1: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        n = 3
        result = generate_parentheses(n)
        try:
            assert result == ['((()))', '(()())', '(())()', '()(())', '()()()'], f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")