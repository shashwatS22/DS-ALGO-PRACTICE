"""
Word Ladder
Difficulty: Hard

Problem: Given beginWord, endWord, and a wordList, return the number of words in the shortest transformation sequence from beginWord to endWord (change one letter at a time, each word must be in the list). Return 0 if no such sequence.

Example 1:
  Input:  beginWord = "hit" endWord = "cog" wordList = ["hot","dot","dog","lot","log","cog...
  Output: 5

Time: O(n·k²), Space: O(n)

Explanation: hit → hot → dot → dog → cog (5 words).

"""

def word_ladder(s: str, t: str) -> Any:  # specify return type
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
        beginWord = 'hit'
        endWord = 'cog'
        wordList = ['hot', 'dot', 'dog', 'lot', 'log', 'cog']
        result = word_ladder(beginWord, endWord, wordList)
        try:
            assert result == 5, f'Test 1: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        beginWord = 'hit'
        endWord = 'cog'
        wordList = ['hot', 'dot', 'dog', 'lot', 'log', 'cog']
        result = word_ladder(beginWord, endWord, wordList)
        try:
            assert result == 5, f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")