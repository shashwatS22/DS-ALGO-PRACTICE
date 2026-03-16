"""
Fruit Into Baskets
Difficulty: Medium

Problem: Given a row of fruit trees where fruits[i] is the type of fruit on tree i, you have two baskets and can pick one fruit per tree. You must pick a contiguous section and each basket holds only one type. Return the maximum fruits you can pick.

Example 1:
  Input:  fruits = [1, 2, 1, 2, 3]...
  Output: 4

Time: O(n), Space: O(1)

Explanation: Pick indices 0–3: [1,2,1,2], two types.

"""

def fruit_into_baskets(s: str, t: str) -> Any:  # specify return type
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
        fruits = [1, 2, 1, 2, 3]
        result = fruit_into_baskets(fruits)
        try:
            assert result == 4, f'Test 1: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        fruits = [1]
        result = fruit_into_baskets(fruits)
        try:
            assert result == 1, f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 3 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        fruits = [1, 1, 1]
        result = fruit_into_baskets(fruits)
        try:
            assert result == 3, f'Test 3: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")