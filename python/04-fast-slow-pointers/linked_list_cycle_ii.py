"""
Linked List Cycle II (Find Start)
Difficulty: Medium

Problem: Given a linked list with a cycle, return the node where the cycle begins. Return null if no cycle.

Example 1:
  Input:  head = [3, 2, 0, -4], pos = 1...
  Output: Node with value 2

Time: O(n), Space: O(1)

"""

def linked_list_cycle_ii(s: str, t: str) -> Any:  # specify return type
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
        head = [3, 2, 0, -4]
        pos = 1
        result = linked_list_cycle_ii(head, pos)
        try:
            assert result == 'Node with value 2', f'Test 1: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        head = [3, 2, 0, -4]
        pos = 1
        result = linked_list_cycle_ii(head, pos)
        try:
            assert result == 'Node with value 2', f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")