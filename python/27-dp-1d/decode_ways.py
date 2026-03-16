"""
Decode Ways
Difficulty: Medium

Problem: A → 1, B → 2, ..., Z → 26. Given a string of digits, return the number of ways to decode it.

Example 1:
  Input:  s = "226"...
  Output: 3

Time: O(n), Space: O(1)

Explanation: "BZ"=226, "VF"=226, "BBF"=2+2+6. Three ways.

"""

def decode_ways() -> Any:  # specify return type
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
        s = '226'
        result = decode_ways(s)
        try:
            assert result == 3, f'Test 1: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        s = '226'
        result = decode_ways(s)
        try:
            assert result == 3, f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")