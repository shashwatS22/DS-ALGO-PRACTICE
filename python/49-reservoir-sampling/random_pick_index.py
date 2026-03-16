"""
Random Pick Index
Difficulty: Medium

Problem: Given an array that may have duplicates, implement pick(target) that returns a random index of target with equal probability.

Example 1:
  Input:  nums = [1, 2, 3, 3, 3] pick(3)  → should return 2, 3, or 4 with equal probabilit...
  Output: One of {2,3,4} for target=3, 0 for target=1

"""

def random_pick_index(nums: list[int], target: int) -> list[int]:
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
        nums = [1, 2, 3, 3, 3]
        result = random_pick_index(nums)
        try:
            assert result == 'One of {2,3,4} for target=3, 0 for target=1', f'Test 1: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        nums = [1, 2, 3, 3, 3]
        result = random_pick_index(nums)
        try:
            assert result == 'One of {2,3,4} for target=3, 0 for target=1', f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")