"""
Alien Dictionary
Difficulty: Hard

Problem: Given a sorted list of alien language words, deduce the order of characters in that language.

Example 1:
  Input:  words = ["wrt","wrf","er","ett","rftt"]...
  Output: "wertf"

Time: O(C), Space: O(1)

"""

def alien_dictionary(s: str, t: str) -> Any:  # specify return type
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
        words = ['wrt', 'wrf', 'er', 'ett', 'rftt']
        result = alien_dictionary(words)
        try:
            assert result == 'wertf', f'Test 1: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        words = ['wrt', 'wrf', 'er', 'ett', 'rftt']
        result = alien_dictionary(words)
        try:
            assert result == 'wertf', f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")