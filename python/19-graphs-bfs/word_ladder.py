"""
Word Ladder




Time: O(n·k²), Space: O(n)

"""

def word_ladder() -> Any:  # specify return type
    pass


if __name__ == "__main__":
    import sys
    quick = "--full" not in sys.argv
    passed = 0
    tests_run = 0
    if quick and 1 > 0:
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
    print(f"PASS ({passed}/{tests_run} tests)")