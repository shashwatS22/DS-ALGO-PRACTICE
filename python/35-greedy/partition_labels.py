"""
Partition Labels
Difficulty: Medium

Problem: Partition string s into as many parts as possible so each letter appears in at most one part. Return the lengths.

Example 1:
  Input:  s = "ababcbacadefegdehijhklij"...
  Output: [9, 7, 8]

Time: O(n), Space: O(1)

"""

def partition_labels() -> Any:  # specify return type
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
        s = 'ababcbacadefegdehijhklij'
        result = partition_labels(s)
        try:
            assert result == [9, 7, 8], f'Test 1: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        s = 'ababcbacadefegdehijhklij'
        result = partition_labels(s)
        try:
            assert result == [9, 7, 8], f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")