"""
Course Schedule (Cycle Detection)
Difficulty: Medium

Problem: There are numCourses courses. Given a list of [course, prerequisite] pairs, return true if it's possible to finish all courses (i.e., no cycle).

Example 1:
  Input:  numCourses = 2 prerequisites = [[1, 0]]...
  Output: true

Example 2:
  Input:  numCourses = 2 prerequisites = [[1,0],[0,1]]...
  Output: false

Time: O(V+E), Space: O(V)

"""

def course_schedule(s: str, t: str) -> Any:  # specify return type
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
        numCourses = 2
        prerequisites = [[1, 0]]
        result = course_schedule(numCourses, prerequisites)
        try:
            assert result == True, f'Test 1: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 2:
        pass  # skip in quick mode
    else:
        tests_run += 1
        numCourses = 2
        prerequisites = [[1, 0], [0, 1]]
        result = course_schedule(numCourses, prerequisites)
        try:
            assert result == False, f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 3 > 2:
        pass  # skip in quick mode
    else:
        tests_run += 1
        numCourses = 2
        prerequisites = [[1, 0]]
        result = course_schedule(numCourses, prerequisites)
        try:
            assert result == True, f'Test 3: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 4 > 2:
        pass  # skip in quick mode
    else:
        tests_run += 1
        numCourses = 2
        prerequisites = [[1, 0], [0, 1]]
        result = course_schedule(numCourses, prerequisites)
        try:
            assert result == False, f'Test 4: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")