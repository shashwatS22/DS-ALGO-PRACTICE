"""
Serialize and Deserialize Binary Tree
Difficulty: Hard

Problem: Design an algorithm to serialize a binary tree to a string and deserialize it back. The serialization format is your choice.

Example 1:
  Input:  root = [1, 2, 3, null, null, 4, 5]...
  Output: serialize → "1,2,3,null,null,4,5" deserialize → same tree

"""

def serialize_deserialize_binary_tree(s: str, t: str) -> Any:  # specify return type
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
        root = [1, 2, 3, null, null, 4, 5]
        result = serialize_deserialize_binary_tree(root)
        try:
            assert result == 'serialize → "1,2,3,null,null,4,5"\ndeserialize → same tree', f'Test 1: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    if quick and 2 > 1:
        pass  # skip in quick mode
    else:
        tests_run += 1
        root = [1, 2, 3, null, null, 4, 5]
        result = serialize_deserialize_binary_tree(root)
        try:
            assert result == 'serialize → "1,2,3,null,null,4,5"\ndeserialize → same tree', f'Test 2: got {result}'
            passed += 1
        except AssertionError as e:
            print(f'FAIL {e}')
            exit(1)
    print(f"PASS ({passed}/{tests_run} tests)")