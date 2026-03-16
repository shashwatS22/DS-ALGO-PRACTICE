"""
Copy List with Random Pointer
Difficulty: Medium

Problem: A linked list where each node has a next and a random pointer (to any node or null). Make a deep copy.

Example 1:
  Input:  head = [[7,null],[13,0],[11,4],[10,2],[1,0]]...
  Output: [[7,null],[13,0],[11,4],[10,2],[1,0]] (deep copy)

Time: O(n), Space: O(1)

"""

def copy_list_random_pointer() -> Any:  # specify return type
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
        head = [[7,null],[13,0],[11,4],[10,2],[1,0]]
        result = copy_list_random_pointer(head)
        try:
            assert result == '[[7,null],[13,0],[11,4],[10,2],[1,0]]\n(deep copy)', f'Test 1: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        head = [[7,null],[13,0],[11,4],[10,2],[1,0]]
        result = copy_list_random_pointer(head)
        try:
            assert result == '[[7,null],[13,0],[11,4],[10,2],[1,0]]\n(deep copy)', f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")