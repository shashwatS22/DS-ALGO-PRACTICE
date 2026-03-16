"""
Palindrome Partitioning II (Min Cuts)
Difficulty: Hard

Problem: Given a string, return the minimum number of cuts so each part is a palindrome.

Example 1:
  Input:  s = "aab"...
  Output: 1

Explanation: Cut: "aa" | "b".

"""

def palindrome_partitioning_ii() -> Any:  # specify return type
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
        result = palindrome_partitioning_ii(s)
        try:
            assert result == 1, f'Test 1: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        s = 'aab'
        result = palindrome_partitioning_ii(s)
        try:
            assert result == 1, f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")