"""
3Sum
Difficulty: Medium

Problem: Given an integer array, return all unique triplets that sum to zero.

Example 1:
  Input:  nums = [-1, 0, 1, 2, -1, -4]...
  Output: [[-1, -1, 2], [-1, 0, 1]]

Time: O(n²), Space: O(1)

"""

def three_sum(nums: list[int]) -> Any:  # specify return type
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
        nums = [-1, 0, 1, 2, -1, -4]
        result = three_sum(nums)
        try:
            got = sorted([sorted(x) for x in result])
            exp = sorted([sorted(x) for x in [[-1, -1, 2], [-1, 0, 1]]])
            assert got == exp, f'Test {i}: got {got}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        nums = []
        result = three_sum(nums)
        try:
            got = sorted([sorted(x) for x in result])
            exp = sorted([sorted(x) for x in []])
            assert got == exp, f'Test {i}: got {got}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 3 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        nums = [0, 0, 0]
        result = three_sum(nums)
        try:
            got = sorted([sorted(x) for x in result])
            exp = sorted([sorted(x) for x in [[0, 0, 0]]])
            assert got == exp, f'Test {i}: got {got}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")