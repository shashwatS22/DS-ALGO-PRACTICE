"""
Linked List Cycle
Difficulty: Easy

Problem: Given a linked list, return true if it contains a cycle.

Example 1:
  Input:  head = [3, 2, 0, -4], pos = 1  (tail connects to node at index 1)...
  Output: true

Example 2:
  Input:  head = [1, 2], pos = -1  (no cycle)...
  Output: false

Time: O(n), Space: O(1)

"""

def linked_list_cycle(s: str, t: str) -> Any:  # specify return type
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
        head = [3, 2, 0, -4]
        pos = 1  (tail connects to node at index 1)
        result = linked_list_cycle(head, pos)
        try:
            assert result == True, f'Test 1: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 2:
        pass  # skip in quick mode
    else:
        tests_run += 1
        head = [1, 2]
        pos = -1  (no cycle)
        result = linked_list_cycle(head, pos)
        try:
            assert result == False, f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 3 > 2:
        pass  # skip in quick mode
    else:
        tests_run += 1
        head = [3, 2, 0, -4]
        pos = 1  (tail connects to node at index 1)
        result = linked_list_cycle(head, pos)
        try:
            assert result == True, f'Test 3: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 4 > 2:
        pass  # skip in quick mode
    else:
        tests_run += 1
        head = [1, 2]
        pos = -1  (no cycle)
        result = linked_list_cycle(head, pos)
        try:
            assert result == False, f'Test 4: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")