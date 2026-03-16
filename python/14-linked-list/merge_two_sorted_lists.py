"""
Merge Two Sorted Lists
Difficulty: Easy

Problem: Merge two sorted linked lists into one sorted list and return its head.

Example 1:
  Input:  list1 = [1, 2, 4] list2 = [1, 3, 4]...
  Output: [1, 1, 2, 3, 4, 4]

Time: O(m+n), Space: O(1)

"""

def merge_two_sorted_lists(s: str, t: str) -> Any:  # specify return type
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
        list1 = [1, 2, 4]
        list2 = [1, 3, 4]
        result = merge_two_sorted_lists(list1, list2)
        try:
            assert result == [1, 1, 2, 3, 4, 4], f'Test 1: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        list1 = [1, 2, 4]
        list2 = [1, 3, 4]
        result = merge_two_sorted_lists(list1, list2)
        try:
            assert result == [1, 1, 2, 3, 4, 4], f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")