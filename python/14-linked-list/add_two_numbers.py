"""
Add Two Numbers
Difficulty: Medium

Problem: Two non-empty linked lists represent two non-negative integers (digits in reverse order). Add and return the sum as a linked list.

Example 1:
  Input:  l1 = [2, 4, 3]   (represents 342) l2 = [5, 6, 4]   (represents 465)...
  Output: [7, 0, 8]         (represents 807)

Time: O(max(m,n)), Space: O(1)

"""

def add_two_numbers(s: str, t: str) -> Any:  # specify return type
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
        l1 = [2, 4, 3]   (represents 342)
        l2 = [5, 6, 4]   (represents 465)
        result = add_two_numbers(l1, l2)
        try:
            assert result == '[7, 0, 8]         (represents 807)', f'Test 1: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        l1 = [2, 4, 3]   (represents 342)
        l2 = [5, 6, 4]   (represents 465)
        result = add_two_numbers(l1, l2)
        try:
            assert result == '[7, 0, 8]         (represents 807)', f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")