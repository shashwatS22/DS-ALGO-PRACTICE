"""
Add and Search Word
Difficulty: Medium

Problem: Design a data structure that supports addWord(word) and search(word) where '.' can match any letter.

Example 1:
  Input:  ["WordDictionary","addWord","addWord","addWord","search","search","search","sear...
  Output: [null,null,null,null,false,true,true,true]

"""

def add_search_word(s: str, t: str) -> Any:  # specify return type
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
        result = add_search_word()
        try:
            assert result == '[null,null,null,null,false,true,true,true]', f'Test 1: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        n = 1
        result = add_search_word(n)
        try:
            assert result == 0, f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")