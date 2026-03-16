"""
Min Stack
Difficulty: Easy

Problem: Design a stack that supports push, pop, top, and getMin in O(1).

Example 1:
  Input:  ["MinStack","push","push","push","getMin","pop","top","getMin"] [[], [-2], [0], ...
  Output: [null, null, null, null, -3, null, 0, -2]

Time: O(1) per op, Space: O(n)

"""

def min_stack(s: str, t: str) -> Any:  # specify return type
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
        result = min_stack()
        try:
            assert result == '[null, null, null, null, -3, null, 0, -2]', f'Test 1: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        n = 1
        result = min_stack(n)
        try:
            assert result == 0, f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")