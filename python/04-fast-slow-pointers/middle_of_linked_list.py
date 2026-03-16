"""
Middle of the Linked List
Difficulty: Easy

Problem: Given the head of a singly linked list, return the middle node. If two middle nodes exist, return the second.

Example 1:
  Input:  head = [1, 2, 3, 4, 5]...
  Output: [3, 4, 5]  (node with value 3)

Example 2:
  Input:  head = [1, 2, 3, 4, 5, 6]...
  Output: [4, 5, 6]  (second middle)

Time: O(n), Space: O(1)

"""

def middle_of_linked_list(s: str, t: str) -> Any:  # specify return type
    pass


if __name__ == "__main__":
    import sys
    quick = "--full" not in sys.argv
    passed = 0
    tests_run = 0
    if quick and 1 > 2:
        pass  # skip in quick mode
    else:
        tests_run += 1
        head = [1, 2, 3, 4, 5]
        result = middle_of_linked_list(head)
        try:
            assert result == '[3, 4, 5]  (node with value 3)', f'Test 1: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 2:
        pass  # skip in quick mode
    else:
        tests_run += 1
        head = [1, 2, 3, 4, 5, 6]
        result = middle_of_linked_list(head)
        try:
            assert result == '[4, 5, 6]  (second middle)', f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 3 > 2:
        pass  # skip in quick mode
    else:
        tests_run += 1
        head = [1, 2, 3, 4, 5]
        result = middle_of_linked_list(head)
        try:
            assert result == '[3, 4, 5]  (node with value 3)', f'Test 3: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 4 > 2:
        pass  # skip in quick mode
    else:
        tests_run += 1
        head = [1, 2, 3, 4, 5, 6]
        result = middle_of_linked_list(head)
        try:
            assert result == '[4, 5, 6]  (second middle)', f'Test 4: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")