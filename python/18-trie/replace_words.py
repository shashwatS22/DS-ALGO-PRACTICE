"""
Replace Words
Difficulty: Medium

Problem: Given a dictionary of roots and a sentence, replace every word in the sentence with the shortest matching root. If no root matches, keep the word.

Example 1:
  Input:  dictionary = ["cat","bat","rat"] sentence = "the cattle was rattled by the batte...
  Output: "the cat was rat by the bat"

"""

def replace_words(s: str, t: str) -> Any:  # specify return type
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
        dictionary = ['cat', 'bat', 'rat']
        sentence = 'the cattle was rattled by the battery'
        result = replace_words(dictionary, sentence)
        try:
            assert result == 'the cat was rat by the bat', f'Test 1: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        dictionary = ['cat', 'bat', 'rat']
        sentence = 'the cattle was rattled by the battery'
        result = replace_words(dictionary, sentence)
        try:
            assert result == 'the cat was rat by the bat', f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")