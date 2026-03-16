"""
Evaluate Division
Difficulty: Medium

Problem: Given equations like A/B = k and queries, compute each query's value. Return -1 if not computable.

Example 1:
  Input:  equations=[["a","b"],["b","c"]] values=[2.0,3.0] queries=[["a","c"],["b","a"],["...
  Output: [6.0, 0.5, -1.0, 1.0, -1.0]

"""

def evaluate_division(s: str, t: str) -> Any:  # specify return type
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
        equations = [['a', 'b'], ['b', 'c']]
        values = [2.0, 3.0]
        queries = [['a', 'c'], ['b', 'a'], ['a', 'e'], ['a', 'a'], ['x', 'x']]
        result = evaluate_division(equations, values, queries)
        try:
            assert result == [6.0, 0.5, -1.0, 1.0, -1.0], f'Test 1: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        equations = [['a', 'b'], ['b', 'c']]
        values = [2.0, 3.0]
        queries = [['a', 'c'], ['b', 'a'], ['a', 'e'], ['a', 'a'], ['x', 'x']]
        result = evaluate_division(equations, values, queries)
        try:
            assert result == [6.0, 0.5, -1.0, 1.0, -1.0], f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")