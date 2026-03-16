"""
Group Anagrams
Difficulty: Medium

Problem: Given an array of strings, group the anagrams together.

Example 1:
  Input:  strs = ["eat","tea","tan","ate","nat","bat"]...
  Output: [["bat"],["nat","tan"],["ate","eat","tea"]]

Time: O(n·k log k), Space: O(n)

"""

def group_anagrams(s: str, t: str) -> Any:  # specify return type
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
        strs = ['eat', 'tea', 'tan', 'ate', 'nat', 'bat']
        result = group_anagrams(strs)
        try:
            assert result == [['bat'], ['nat', 'tan'], ['ate', 'eat', 'tea']], f'Test 1: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        strs = ['eat', 'tea', 'tan', 'ate', 'nat', 'bat']
        result = group_anagrams(strs)
        try:
            assert result == [['bat'], ['nat', 'tan'], ['ate', 'eat', 'tea']], f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")