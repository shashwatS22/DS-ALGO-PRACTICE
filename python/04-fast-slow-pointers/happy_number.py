"""
Happy Number
Difficulty: Easy

Problem: A happy number ends in 1 when you repeatedly replace it with the sum of squares of its digits. Detect using cycle detection.

Example 1:
  Input:  n = 19...
  Output: true

Example 2:
  Input:  n = 2...
  Output: false

Time: O(log n), Space: O(1)

Explanation: 1²+9²=82 → 8²+2²=68 → 6²+8²=100 → 1²+0²+0²=1 ✓

"""

def happy_number(s: str, t: str) -> Any:  # specify return type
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
        n = 19
        result = happy_number(n)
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
        n = 2
        result = happy_number(n)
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
        n = 19
        result = happy_number(n)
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
        n = 2
        result = happy_number(n)
        try:
            assert result == False, f'Test 4: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")