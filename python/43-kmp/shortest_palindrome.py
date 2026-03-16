"""
Shortest Palindrome
Difficulty: Hard

Problem: Given a string s, add the fewest characters in front to make it a palindrome.

Example 1:
  Input:  s = "aacecaaa"...
  Output: "aaacecaaa"

"""

def shortest_palindrome() -> Any:  # specify return type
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
        s = 'aacecaaa'
        result = shortest_palindrome(s)
        try:
            assert result == 'aaacecaaa', f'Test 1: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        s = 'abcd'
        result = shortest_palindrome(s)
        try:
            assert result == 'dcbabcd', f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")