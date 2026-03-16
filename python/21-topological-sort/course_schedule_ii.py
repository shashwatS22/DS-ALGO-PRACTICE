"""
Course Schedule II
Difficulty: Medium

Problem: Return the ordering of courses to finish all courses given prerequisites. Return empty array if impossible.

Example 1:
  Input:  numCourses = 4 prerequisites = [[1,0],[2,0],[3,1],[3,2]]...
  Output: [0, 1, 2, 3]  (or [0, 2, 1, 3])

Time: O(V+E), Space: O(V)

"""

def course_schedule_ii(s: str, t: str) -> Any:  # specify return type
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
        numCourses = 4
        prerequisites = [[1, 0], [2, 0], [3, 1], [3, 2]]
        result = course_schedule_ii(numCourses, prerequisites)
        try:
            assert result == '[0, 1, 2, 3]  (or [0, 2, 1, 3])', f'Test 1: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        numCourses = 4
        prerequisites = [[1, 0], [2, 0], [3, 1], [3, 2]]
        result = course_schedule_ii(numCourses, prerequisites)
        try:
            assert result == '[0, 1, 2, 3]  (or [0, 2, 1, 3])', f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")