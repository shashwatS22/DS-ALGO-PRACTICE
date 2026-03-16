"""
Koko Eating Bananas
Difficulty: Medium

Problem: Koko has n piles of bananas. She has h hours to eat all of them. Each hour she eats at most k bananas from one pile. Find the minimum integer k.

Example 1:
  Input:  piles = [3, 6, 7, 11] h = 8...
  Output: 4

Time: O(n log range), Space: O(1)

"""

def koko_eating_bananas() -> Any:  # specify return type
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
        piles = [3, 6, 7, 11]
        h = 8
        result = koko_eating_bananas(piles, h)
        try:
            assert result == 4, f'Test 1: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        piles = [1]
        h = 1
        result = koko_eating_bananas(piles, h)
        try:
            assert result == 1, f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 3 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        piles = [3, 6, 7, 11]
        h = 4
        result = koko_eating_bananas(piles, h)
        try:
            assert result == 11, f'Test 3: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")