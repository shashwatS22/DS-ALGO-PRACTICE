"""
Satisfiability of Equality Equations
Difficulty: Medium

Problem: Given equations like "a==b" and "a!=b", return true if all equations can be satisfied simultaneously.

Example 1:
  Input:  equations = ["a==b","b!=a"]...
  Output: false

Time: O(n), Space: O(n)

"""

def equations_possible(s: str, t: str) -> Any:  # specify return type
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
        equations = ['a==b', 'b!=a']
        result = equations_possible(equations)
        try:
            assert result == False, f'Test 1: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        equations = ['a==b', 'b!=a']
        result = equations_possible(equations)
        try:
            assert result == False, f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")