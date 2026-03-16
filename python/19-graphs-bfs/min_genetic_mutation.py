"""
Minimum Genetic Mutation
Difficulty: Hard

Problem: A gene string changes one character at a time through valid mutations (in a bank). Return minimum mutations from start to end, or -1 if impossible.

Example 1:
  Input:  startGene = "AACCGGTT" endGene   = "AACCGGTA" bank      = ["AACCGGTA"]...
  Output: 1

Time: O(n), Space: O(n)

"""

def min_genetic_mutation(s: str, t: str) -> Any:  # specify return type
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
        startGene = 'AACCGGTT'
        endGene = 'AACCGGTA'
        bank = ['AACCGGTA']
        result = min_genetic_mutation(startGene, endGene, bank)
        try:
            assert result == 1, f'Test 1: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        startGene = 'AACCGGTT'
        endGene = 'AACCGGTA'
        bank = ['AACCGGTA']
        result = min_genetic_mutation(startGene, endGene, bank)
        try:
            assert result == 1, f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")