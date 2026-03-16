"""
LRU Cache
Difficulty: Hard

Problem: Design a data structure implementing LRU cache with get(key) and put(key,value) in O(1). Evict least recently used when capacity is exceeded.

Example 1:
  Input:  ["LRUCache","put","put","get","put","get","put","get","get","get"] [[2],[1,1],[2...
  Output: [null,null,null,1,null,-1,null,-1,3,4]

Time: O(1) per op, Space: O(capacity)

"""

def lru_cache() -> Any:  # specify return type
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
        result = lru_cache()
        try:
            assert result == '[null,null,null,1,null,-1,null,-1,3,4]', f'Test 1: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        n = 1
        result = lru_cache(n)
        try:
            assert result == 0, f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")