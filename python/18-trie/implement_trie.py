"""
Implement Trie
Difficulty: Medium

Problem: Implement a Trie with insert(word), search(word), and startsWith(prefix).

Example 1:
  Input:  ["Trie","insert","search","search","startsWith","insert","search"] [[],["apple"]...
  Output: [null, null, true, false, true, null, true]

"""

def implement_trie(s: str, t: str) -> Any:  # specify return type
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
        result = implement_trie()
        try:
            assert result == '[null, null, true, false, true, null, true]', f'Test 1: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        n = 1
        result = implement_trie(n)
        try:
            assert result == 0, f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")