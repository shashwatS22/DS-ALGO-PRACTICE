"""
Combination Sum
Difficulty: Medium

Problem: Given distinct candidates and a target, return all unique combinations that sum to target. Same number may be used multiple times.

Example 1:
  Input:  candidates = [2, 3, 6, 7] target = 7...
  Output: [[2,2,3],[7]]

Time: O(n^(t/m)), Space: O(t/m)

"""

def combination_sum(s: str, t: str) -> Any:  # specify return type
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
        candidates = [2, 3, 6, 7]
        target = 7
        result = combination_sum(candidates, target)
        try:
            assert result == [[2, 2, 3], [7]], f'Test 1: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        candidates = [2, 3, 6, 7]
        target = 7
        result = combination_sum(candidates, target)
        try:
            assert result == [[2, 2, 3], [7]], f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")