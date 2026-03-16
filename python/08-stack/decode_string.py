"""
Decode String
Difficulty: Medium

Problem: Given an encoded string where k[encoded_string] means the encoded_string repeated k times, decode it.

Example 1:
  Input:  s = "3[a]2[bc]"...
  Output: "aaabcbc"

Example 2:
  Input:  s = "3[a2[c]]"...
  Output: "accaccacc"

Time: O(n), Space: O(n)

"""

def decode_string() -> Any:  # specify return type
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
        s = '3[a]2[bc]'
        result = decode_string(s)
        try:
            assert result == 'aaabcbc', f'Test 1: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 2:
        pass  # skip in quick mode
    else:
        tests_run += 1
        s = '3[a2[c]]'
        result = decode_string(s)
        try:
            assert result == 'accaccacc', f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 3 > 2:
        pass  # skip in quick mode
    else:
        tests_run += 1
        s = '3[a]2[bc]'
        result = decode_string(s)
        try:
            assert result == 'aaabcbc', f'Test 3: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 4 > 2:
        pass  # skip in quick mode
    else:
        tests_run += 1
        s = '3[a2[c]]'
        result = decode_string(s)
        try:
            assert result == 'accaccacc', f'Test 4: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")