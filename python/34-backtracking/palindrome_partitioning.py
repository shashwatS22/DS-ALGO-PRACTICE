"""
Palindrome Partitioning
Difficulty: Medium

Problem: Partition s such that every substring is a palindrome. Return all possible partitionings.

Example 1:
  Input:  s = "aab"...
  Output: [["a","a","b"],["aa","b"]]

Time: O(n × 2ⁿ), Space: O(n)

"""

def palindrome_partitioning() -> Any:  # specify return type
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
        s = 'aab'
        result = palindrome_partitioning(s)
        try:
            assert result == [['a', 'a', 'b'], ['aa', 'b']], f'Test 1: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        s = 'aab'
        result = palindrome_partitioning(s)
        try:
            assert result == [['a', 'a', 'b'], ['aa', 'b']], f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")