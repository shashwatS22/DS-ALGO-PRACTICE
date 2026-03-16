"""
Maximal Square
Difficulty: Medium

Problem: Given a binary matrix of '0's and '1's, find the largest square containing only '1's and return its area.

Example 1:
  Input:  matrix = [   ["1","0","1","0","0"],   ["1","0","1","1","1"],   ["1","1","1","1",...
  Output: 4

"""

def maximal_square() -> Any:  # specify return type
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
        result = maximal_square(matrix)
        try:
            assert result == 4, f'Test 1: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        matrix = [
        result = maximal_square(matrix)
        try:
            assert result == 4, f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")