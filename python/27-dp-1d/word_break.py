"""
Word Break
Difficulty: Medium

Problem: Given a string and a wordDict, return true if s can be segmented into a space-separated sequence of dictionary words.

Example 1:
  Input:  s = "leetcode" wordDict = ["leet","code"]...
  Output: true

Time: O(n²), Space: O(n)

"""

def word_break(s: str, t: str) -> Any:  # specify return type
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
        s = 'leetcode'
        wordDict = ['leet', 'code']
        result = word_break(s, wordDict)
        try:
            assert result == True, f'Test 1: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        s = 'leetcode'
        wordDict = ['leet', 'code']
        result = word_break(s, wordDict)
        try:
            assert result == True, f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")