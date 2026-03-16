"""
Task Scheduler
Difficulty: Medium

Problem: Given tasks (letters) and n (cooldown between same tasks), return the minimum intervals needed to execute all tasks.

Example 1:
  Input:  tasks = ["A","A","A","B","B","B"] n = 2...
  Output: 8

Time: O(n), Space: O(1)

Explanation: A→B→idle→A→B→idle→A→B.

"""

def task_scheduler(s: str, t: str) -> Any:  # specify return type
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
        tasks = ['A', 'A', 'A', 'B', 'B', 'B']
        n = 2
        result = task_scheduler(tasks, n)
        try:
            assert result == 8, f'Test 1: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        tasks = ['A', 'A', 'A', 'B', 'B', 'B']
        n = 2
        result = task_scheduler(tasks, n)
        try:
            assert result == 8, f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")