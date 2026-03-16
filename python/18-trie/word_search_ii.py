"""
Word Search II
Difficulty: Hard

Problem: Given an m×n board and a list of words, return all words on the board. Each cell used at most once per word.

Example 1:
  Input:  board = [["o","a","a","n"],["e","t","a","e"],["i","h","k","r"],["i","f","l","v"]...
  Output: ["eat","oath"]

"""

def word_search_ii(s: str, t: str) -> Any:  # specify return type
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
        board = [['o', 'a', 'a', 'n'], ['e', 't', 'a', 'e'], ['i', 'h', 'k', 'r'], ['i', 'f', 'l', 'v']]
        words = ['oath', 'pea', 'eat', 'rain']
        result = word_search_ii(board, words)
        try:
            assert result == ['eat', 'oath'], f'Test 1: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        board = [['o', 'a', 'a', 'n'], ['e', 't', 'a', 'e'], ['i', 'h', 'k', 'r'], ['i', 'f', 'l', 'v']]
        words = ['oath', 'pea', 'eat', 'rain']
        result = word_search_ii(board, words)
        try:
            assert result == ['eat', 'oath'], f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")