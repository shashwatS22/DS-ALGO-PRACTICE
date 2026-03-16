"""
Ones and Zeroes
Difficulty: Medium

Problem: Given binary strings and limits m (max 0s) and n (max 1s), find the largest subset within both limits.

Example 1:
  Input:  strs = ["10","0001","111001","1","0"] m = 5, n = 3...
  Output: 4

"""

def ones_and_zeroes(s: str, t: str) -> Any:  # specify return type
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
        strs = ['10', '0001', '111001', '1', '0']
        m = 5
        n = 3
        result = ones_and_zeroes(strs, m, n)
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
        strs = ['10', '0001', '111001', '1', '0']
        m = 5
        n = 3
        result = ones_and_zeroes(strs, m, n)
        try:
            assert result == 4, f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")