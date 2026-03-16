"""
Distribute Repeating Integers
Difficulty: Hard

Problem: n customers each need quantity[i] units. m types of supply with cnt[i] units each. Assign each customer one supply type. Return true if all customers can be satisfied.

Example 1:
  Input:  nums = [1,2,3,4] quantity = [2]...
  Output: false

"""

def distribute_repeating_integers(nums: list[int]) -> Any:  # specify return type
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
        nums = [1, 2, 3, 4]
        quantity = [2]
        result = distribute_repeating_integers(nums, quantity)
        try:
            assert result == False, f'Test 1: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        nums = [1, 2, 3, 4]
        quantity = [2]
        result = distribute_repeating_integers(nums, quantity)
        try:
            assert result == False, f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")