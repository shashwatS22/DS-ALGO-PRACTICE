"""
Edit Distance
Difficulty: Hard

Problem: Given two strings, return the minimum operations (insert, delete, replace) to convert word1 to word2.

Example 1:
  Input:  word1 = "horse" word2 = "ros"...
  Output: 3

Time: O(mn), Space: O(mn)

Explanation: horse→rorse(replace h→r)→rose(remove r)→ros(remove e).

"""

def edit_distance() -> Any:  # specify return type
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
        word1 = 'horse'
        word2 = 'ros'
        result = edit_distance(word1, word2)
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
        word1 = 'horse'
        word2 = 'ros'
        result = edit_distance(word1, word2)
        try:
            assert result == 3, f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")