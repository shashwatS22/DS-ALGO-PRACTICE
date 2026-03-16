"""
Open the Lock
Difficulty: Hard

Problem: You have a 4-wheel lock (each 0–9). You start at "0000". Given a list of deadends and a target, find the minimum number of turns to reach the target. Return -1 if impossible.

Example 1:
  Input:  deadends = ["0201","0101","0102","1212","2002"] target = "0202"...
  Output: 6

Time: O(10⁴), Space: O(10⁴)

"""

def open_the_lock(s: str, t: str) -> Any:  # specify return type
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
        deadends = ['0201', '0101', '0102', '1212', '2002']
        target = '0202'
        result = open_the_lock(deadends, target)
        try:
            assert result == 6, f'Test 1: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        deadends = ['0201', '0101', '0102', '1212', '2002']
        target = '0202'
        result = open_the_lock(deadends, target)
        try:
            assert result == 6, f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")