"""
Asteroid Collision
Difficulty: Medium

Problem: Given asteroids in a row (positive = right, negative = left, absolute value = size), find the state after all collisions. When two meet, the smaller explodes; equal size both explode.

Example 1:
  Input:  asteroids = [5, 10, -5]...
  Output: [5, 10]

Example 2:
  Input:  asteroids = [8, -8]...
  Output: []

Time: O(n), Space: O(n)

"""

def asteroid_collision(s: str, t: str) -> Any:  # specify return type
    pass


if __name__ == "__main__":
    import sys
    quick = "--full" not in sys.argv
    passed = 0
    tests_run = 0
    if quick and 1 > 2:
        pass  # skip in quick mode
    else:
        tests_run += 1
        asteroids = [5, 10, -5]
        result = asteroid_collision(asteroids)
        try:
            assert result == [5, 10], f'Test 1: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 2:
        pass  # skip in quick mode
    else:
        tests_run += 1
        asteroids = [8, -8]
        result = asteroid_collision(asteroids)
        try:
            assert result == [], f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 3 > 2:
        pass  # skip in quick mode
    else:
        tests_run += 1
        asteroids = [5, 10, -5]
        result = asteroid_collision(asteroids)
        try:
            assert result == [5, 10], f'Test 3: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 4 > 2:
        pass  # skip in quick mode
    else:
        tests_run += 1
        asteroids = [8, -8]
        result = asteroid_collision(asteroids)
        try:
            assert result == [], f'Test 4: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")