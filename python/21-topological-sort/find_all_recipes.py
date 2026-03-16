"""
Find All Possible Recipes
Difficulty: Medium

Problem: Given recipes (each needs ingredients), available supplies, and ingredient lists, return all recipes you can create.

Example 1:
  Input:  recipes = ["bread"] ingredients = [["yeast","flour"]] supplies = ["yeast","flour...
  Output: ["bread"]

"""

def find_all_recipes(s: str, t: str) -> Any:  # specify return type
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
        recipes = ['bread']
        ingredients = [['yeast', 'flour']]
        supplies = ['yeast', 'flour', 'corn']
        result = find_all_recipes(recipes, ingredients, supplies)
        try:
            assert result == ['bread'], f'Test 1: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        recipes = ['bread']
        ingredients = [['yeast', 'flour']]
        supplies = ['yeast', 'flour', 'corn']
        result = find_all_recipes(recipes, ingredients, supplies)
        try:
            assert result == ['bread'], f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")