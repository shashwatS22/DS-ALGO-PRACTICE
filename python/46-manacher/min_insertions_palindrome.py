"""
Minimum Insertions to Make String Palindrome
Difficulty: Hard

Problem: Find the minimum number of characters to insert to make s a palindrome.

Example 1:
  Input:  s = "zzazz"...
  Output: 0

Example 2:
  Input:  s = "mbadm"...
  Output: 2

"""

def min_insertions_palindrome() -> Any:  # specify return type
    pass


if __name__ == "__main__":
    import sys
    quick = "--full" not in sys.argv
    passed = 0
    tests_run = 0
    if quick and 1 > 2:
        pass  # skip in quick mode
    else:
        tests_run += 1
        s = 'zzazz'
        result = min_insertions_palindrome(s)
        try:
            assert result == 0, f'Test 1: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 2:
        pass  # skip in quick mode
    else:
        tests_run += 1
        s = 'mbadm'
        result = min_insertions_palindrome(s)
        try:
            assert result == 2, f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 3 > 2:
        pass  # skip in quick mode
    else:
        tests_run += 1
        s = 'zzazz'
        result = min_insertions_palindrome(s)
        try:
            assert result == 0, f'Test 3: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 4 > 2:
        pass  # skip in quick mode
    else:
        tests_run += 1
        s = 'mbadm'
        result = min_insertions_palindrome(s)
        try:
            assert result == 2, f'Test 4: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")