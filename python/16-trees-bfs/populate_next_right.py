"""
Populating Next Right Pointers
Difficulty: Medium

Problem: Fill each node's next pointer to its right neighbor at the same level. Use O(1) extra space (no queue — use already-set pointers). Perfect binary tree guaranteed.

Example 1:
  Input:  root = [1,2,3,4,5,6,7]...
  Output: [1→#, 2→3→#, 4→5→6→7→#]

"""

def populate_next_right() -> Any:  # specify return type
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
        root = [1, 2, 3, 4, 5, 6, 7]
        result = populate_next_right(root)
        try:
            assert result == '[1→#, 2→3→#, 4→5→6→7→#]', f'Test 1: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        root = [1, 2, 3, 4, 5, 6, 7]
        result = populate_next_right(root)
        try:
            assert result == '[1→#, 2→3→#, 4→5→6→7→#]', f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")