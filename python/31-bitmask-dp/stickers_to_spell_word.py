"""
Stickers to Spell Word
Difficulty: Hard

Problem: Given sticker strings (unlimited supply), find the minimum number of stickers to spell the target word. Return -1 if impossible.

Example 1:
  Input:  stickers = ["with","example","science"] target = "thehat"...
  Output: 3

"""

def stickers_to_spell_word(s: str, t: str) -> Any:  # specify return type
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
        stickers = ['with', 'example', 'science']
        target = 'thehat'
        result = stickers_to_spell_word(stickers, target)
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
        stickers = ['with', 'example', 'science']
        target = 'thehat'
        result = stickers_to_spell_word(stickers, target)
        try:
            assert result == 3, f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")