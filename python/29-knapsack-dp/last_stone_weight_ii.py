"""
Last Stone Weight II
Difficulty: Medium

Problem: Split stones into two groups; smash them together. Minimize the resulting total. (Same as minimize the absolute difference of two subsets.)

Example 1:
  Input:  stones = [2, 7, 4, 1, 8, 1]...
  Output: 1

"""

def last_stone_weight_ii(s: str, t: str) -> Any:  # specify return type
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
        stones = [2, 7, 4, 1, 8, 1]
        result = last_stone_weight_ii(stones)
        try:
            assert result == 1, f'Test 1: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        stones = [2, 7, 4, 1, 8, 1]
        result = last_stone_weight_ii(stones)
        try:
            assert result == 1, f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")