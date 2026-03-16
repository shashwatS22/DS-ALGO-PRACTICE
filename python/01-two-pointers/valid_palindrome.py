"""
Valid Palindrome
Difficulty: Easy

Problem: Given a string, return true if it reads the same after keeping only alphanumeric characters and converting to lowercase.

Example 1:
  Input:  s = "A man, a plan, a canal: Panama"...
  Output: true

Example 2:
  Input:  s = "race a car"...
  Output: false

Time: O(n), Space: O(1)

"""

def valid_palindrome(s: str, t: str) -> Any:  # specify return type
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
        s = 'A man, a plan, a canal: Panama'
        result = valid_palindrome(s)
        try:
            assert result == True, f'Test 1: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 2:
        pass  # skip in quick mode
    else:
        tests_run += 1
        s = 'race a car'
        result = valid_palindrome(s)
        try:
            assert result == False, f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 3 > 2:
        pass  # skip in quick mode
    else:
        tests_run += 1
        s = ''
        result = valid_palindrome(s)
        try:
            assert result == True, f'Test 3: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 4 > 2:
        pass  # skip in quick mode
    else:
        tests_run += 1
        s = 'a'
        result = valid_palindrome(s)
        try:
            assert result == True, f'Test 4: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 5 > 2:
        pass  # skip in quick mode
    else:
        tests_run += 1
        s = 'ab'
        result = valid_palindrome(s)
        try:
            assert result == False, f'Test 5: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")