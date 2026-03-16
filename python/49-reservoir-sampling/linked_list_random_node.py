"""
Linked List Random Node
Difficulty: Medium

Problem: Given a singly linked list, return a random node's value such that each node is equally likely. The list size is unknown.

Example 1:
  Input:  head = [1, 2, 3] getRandom() called multiple times...
  Output: Each of 1, 2, 3 returned with probability 1/3

"""

def linked_list_random_node(s: str, t: str) -> Any:  # specify return type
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
        head = [1, 2, 3]
        result = linked_list_random_node(head)
        try:
            assert result == 'Each of 1, 2, 3 returned with probability 1/3', f'Test 1: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        head = [1, 2, 3]
        result = linked_list_random_node(head)
        try:
            assert result == 'Each of 1, 2, 3 returned with probability 1/3', f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")