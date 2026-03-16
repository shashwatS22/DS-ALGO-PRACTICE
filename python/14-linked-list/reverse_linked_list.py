"""
Reverse Linked List
Difficulty: Easy

Problem: Reverse a singly linked list. Return the new head.

Example 1:
  Input:  head = [1, 2, 3, 4, 5]...
  Output: [5, 4, 3, 2, 1]

Time: O(n), Space: O(1)

"""

def reverse_linked_list() -> Any:  # specify return type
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
        result = reverse_linked_list(head)
        try:
            assert result == [5, 4, 3, 2, 1], f'Test 1: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        head = [1, 2, 3, 4, 5]
        result = reverse_linked_list(head)
        try:
            assert result == [5, 4, 3, 2, 1], f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")