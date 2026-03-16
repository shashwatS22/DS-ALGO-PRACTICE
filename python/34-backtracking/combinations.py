"""
Combinations
Difficulty: Medium

Problem: Given n and k, return all possible combinations of k numbers from [1..n].

Example 1:
  Input:  n = 4, k = 2...
  Output: [[1,2],[1,3],[1,4],[2,3],[2,4],[3,4]]

Time: O(C(n,k)), Space: O(k)

"""

def combinations() -> Any:  # specify return type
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
        n = 4
        k = 2
        result = combinations(n, k)
        try:
            assert result == [[1, 2], [1, 3], [1, 4], [2, 3], [2, 4], [3, 4]], f'Test 1: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        n = 4
        k = 2
        result = combinations(n, k)
        try:
            assert result == [[1, 2], [1, 3], [1, 4], [2, 3], [2, 4], [3, 4]], f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")