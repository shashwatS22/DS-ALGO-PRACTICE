# Bst

---

### Concept
BST invariant: `left subtree < node < right subtree`. In-order traversal of a BST yields sorted output. BST operations (search, insert, delete) are O(h) where h = height; O(log n) for balanced, O(n) worst case.

---

### Template A — Validate BST

```
fn is_valid(node, min_val=-inf, max_val=+inf):
    if not node: return true
    if node.val <= min_val or node.val >= max_val:
        return false
    return (is_valid(node.left,  min_val, node.val) and
            is_valid(node.right, node.val, max_val))
```

---

### Template B — Kth Smallest (In-Order)

```
count = 0
result = None

fn in_order(node):
    if not node: return
    in_order(node.left)
    count++
    if count == k:
        result = node.val
        return
    in_order(node.right)

in_order(root)
return result
```

---

### Template C — BST Insert

```
fn insert(node, val):
    if not node: return TreeNode(val)
    if val < node.val:
        node.left  = insert(node.left,  val)
    else:
        node.right = insert(node.right, val)
    return node
```

---

### Template D — BST Delete

```
fn delete(node, key):
    if not node: return null
    if key < node.val:
        node.left  = delete(node.left,  key)
    elif key > node.val:
        node.right = delete(node.right, key)
    else:
        if not node.left:  return node.right
        if not node.right: return node.left
        // Two children: replace with in-order successor (min of right subtree)
        successor = find_min(node.right)
        node.val = successor.val
        node.right = delete(node.right, successor.val)
    return node
```

---

### Classic Problems

1. Validate Binary Search Tree — LC 98
2. Kth Smallest Element in BST — LC 230
3. Lowest Common Ancestor of BST — LC 235
4. Convert Sorted Array to BST — LC 108
5. Convert BST to Greater Tree — LC 538
6. Binary Search Tree Iterator — LC 173
7. Recover Binary Search Tree — LC 99
8. Delete Node in BST — LC 450
9. Insert into BST — LC 701
10. Two Sum IV (BST input) — LC 653

---

---

## Problems in This Folder

| Problem | File |
|---------|------|
| Bst Iterator | `bst_iterator.py` |
| Delete Node Bst | `delete_node_bst.py` |
| Kth Smallest Bst | `kth_smallest_bst.py` |
| Recover Bst | `recover_bst.py` |
| Search Bst | `search_bst.py` |
| Sorted Array To Bst | `sorted_array_to_bst.py` |
| Validate Bst | `validate_bst.py` |
