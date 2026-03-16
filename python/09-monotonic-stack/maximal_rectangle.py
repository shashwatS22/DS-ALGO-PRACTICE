"""
Maximal Rectangle
Difficulty: Hard

Problem: Given a binary matrix of 0s and 1s, find the largest rectangle containing only 1s.

Example 1:
  Input:  matrix = [   ["1","0","1","0","0"],   ["1","0","1","1","1"],   ["1","1","1","1",...
  Output: 6

Time: O(mn), Space: O(n)

"""

def maximal_rectangle() -> Any:  # specify return type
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
        matrix = [
        result = maximal_rectangle(matrix)
        try:
            assert result == 6, f'Test 1: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        matrix = [
        result = maximal_rectangle(matrix)
        try:
            assert result == 6, f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")