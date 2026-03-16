"""
Letter Combinations of Phone Number
Difficulty: Medium

Problem: Given a string of digits (2–9), return all possible letter combinations they could represent (phone keypad mapping).

Example 1:
  Input:  digits = "23"...
  Output: ["ad","ae","af","bd","be","bf","cd","ce","cf"]

Time: O(4ⁿ), Space: O(n)

"""

def letter_combinations(s: str, t: str) -> Any:  # specify return type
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
        digits = '23'
        result = letter_combinations(digits)
        try:
            assert result == ['ad', 'ae', 'af', 'bd', 'be', 'bf', 'cd', 'ce', 'cf'], f'Test 1: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        digits = '23'
        result = letter_combinations(digits)
        try:
            assert result == ['ad', 'ae', 'af', 'bd', 'be', 'bf', 'cd', 'ce', 'cf'], f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")