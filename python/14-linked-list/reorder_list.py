"""
Reorder List
Difficulty: Medium

Problem: Given a linked list L0→L1→…→Ln, reorder it to L0→Ln→L1→Ln-1→L2→Ln-2→…

Example 1:
  Input:  head = [1, 2, 3, 4]...
  Output: [1, 4, 2, 3]

Time: O(n), Space: O(1)

"""

def reorder_list() -> Any:  # specify return type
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
        head = [1, 2, 3, 4]
        result = reorder_list(head)
        try:
            assert result == [1, 4, 2, 3], f'Test 1: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        head = [1, 2, 3, 4]
        result = reorder_list(head)
        try:
            assert result == [1, 4, 2, 3], f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")