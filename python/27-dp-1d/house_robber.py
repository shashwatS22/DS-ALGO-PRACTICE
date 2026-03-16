"""
House Robber
Difficulty: Medium

Problem: Rob houses along a street without robbing two adjacent houses. Return the maximum amount you can rob.

Example 1:
  Input:  nums = [2, 7, 9, 3, 1]...
  Output: 12

Time: O(n), Space: O(1)

Explanation: Rob houses 1, 3, 5 (2+9+1=12).

"""

def house_robber(nums: list[int]) -> Any:  # specify return type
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
        nums = [2, 7, 9, 3, 1]
        result = house_robber(nums)
        try:
            assert result == 12, f'Test 1: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        nums = [2, 7, 9, 3, 1]
        result = house_robber(nums)
        try:
            assert result == 12, f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")