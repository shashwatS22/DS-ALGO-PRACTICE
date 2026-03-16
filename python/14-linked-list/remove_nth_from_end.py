"""
Remove Nth Node From End
Difficulty: Medium

Problem: Given a linked list and n, remove the nth node from the end and return the head.

Example 1:
  Input:  head = [1, 2, 3, 4, 5] n = 2...
  Output: [1, 2, 3, 5]

Time: O(n), Space: O(1)

"""

def remove_nth_from_end() -> Any:  # specify return type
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
        head = [1, 2, 3, 4, 5]
        n = 2
        result = remove_nth_from_end(head, n)
        try:
            assert result == [1, 2, 3, 5], f'Test 1: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        head = [1, 2, 3, 4, 5]
        n = 2
        result = remove_nth_from_end(head, n)
        try:
            assert result == [1, 2, 3, 5], f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")