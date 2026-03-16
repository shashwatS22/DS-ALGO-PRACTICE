"""
Merge K Sorted Lists
Difficulty: Hard

Problem: Merge k sorted linked lists and return one sorted list.

Example 1:
  Input:  lists = [[1,4,5],[1,3,4],[2,6]]...
  Output: [1, 1, 2, 3, 4, 4, 5, 6]

Time: O(n log k), Space: O(k)

"""

def merge_k_sorted_lists(s: str, t: str) -> Any:  # specify return type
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
        lists = [[1, 4, 5], [1, 3, 4], [2, 6]]
        result = merge_k_sorted_lists(lists)
        try:
            assert result == [1, 1, 2, 3, 4, 4, 5, 6], f'Test 1: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        lists = [[1, 4, 5], [1, 3, 4], [2, 6]]
        result = merge_k_sorted_lists(lists)
        try:
            assert result == [1, 1, 2, 3, 4, 4, 5, 6], f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")