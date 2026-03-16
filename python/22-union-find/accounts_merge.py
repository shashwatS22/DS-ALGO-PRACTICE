"""
Accounts Merge
Difficulty: Medium

Problem: Given a list of accounts (name + emails), merge accounts sharing at least one email. Return sorted merged accounts.

Example 1:
  Input:  accounts = [   ["John","johnsmith@mail.com","john_newyork@mail.com"],   ["John",...
  Output: [   ["John","john00@mail.com","john_newyork@mail.com","johnsmith@mail.com"],   [

Time: O(n·k log n), Space: O(n)

"""

def accounts_merge(s: str, t: str) -> Any:  # specify return type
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
        accounts = [
        result = accounts_merge(accounts)
        try:
            assert result == [['John', 'john00@mail.com', 'john_newyork@mail.com', 'johnsmith@mail.com'], ['Mary', 'mary@mail.com'], ['John', 'johnnybravo@mail.com']], f'Test 1: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        accounts = [
        result = accounts_merge(accounts)
        try:
            assert result == [['John', 'john00@mail.com', 'john_newyork@mail.com', 'johnsmith@mail.com'], ['Mary', 'mary@mail.com'], ['John', 'johnnybravo@mail.com']], f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")