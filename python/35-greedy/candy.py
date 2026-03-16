"""
Candy
Difficulty: Hard

Problem: Children in a row with ratings. Give each child ≥1 candy. Children with higher rating than neighbors get more candy. Find minimum total candies.

Example 1:
  Input:  ratings = [1, 0, 2]...
  Output: 5

Explanation: [2,1,2] candies.

"""

def candy(s: str, t: str) -> Any:  # specify return type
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
        ratings = [1, 0, 2]
        result = candy(ratings)
        try:
            assert result == 5, f'Test 1: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        ratings = [1, 0, 2]
        result = candy(ratings)
        try:
            assert result == 5, f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")