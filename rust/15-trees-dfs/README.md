# Trees Dfs

---

### Concept
Recursively visit all nodes. The three traversal orders (pre, in, post) correspond to when you process the current node relative to its children. Most tree problems reduce to: identify what information each subtree returns, how to combine it, and what the base case is.

### When to Use
- Path sum problems
- Depth / height calculations
- Lowest common ancestor
- Diameter, max path sum
- Tree construction / reconstruction
- Validation (BST, balanced, symmetric)

---

### Core DFS Structure

```
fn dfs(node) -> ReturnType:
    // Base case
    if node is null:
        return base_value

    // Recurse
    left_result  = dfs(node.left)
    right_result = dfs(node.right)

    // Combine and return
    return combine(node.val, left_result, right_result)
```

---

### Template A — Max Depth

```
fn max_depth(node):
    if not node: return 0
    return 1 + max(max_depth(node.left), max_depth(node.right))
```

---

### Template B — Diameter (longest path between any two nodes)

```
max_diam = 0

fn depth(node):
    if not node: return 0
    left  = depth(node.left)
    right = depth(node.right)
    max_diam = max(max_diam, left + right)   // path through this node
    return 1 + max(left, right)              // depth for parent

depth(root)
return max_diam
```

---

### Template C — Max Path Sum

```
max_sum = -infinity

fn max_gain(node):
    if not node: return 0
    left_gain  = max(max_gain(node.left),  0)   // discard negative
    right_gain = max(max_gain(node.right), 0)
    max_sum = max(max_sum, node.val + left_gain + right_gain)  // path through node
    return node.val + max(left_gain, right_gain)               // return one branch

max_gain(root)
return max_sum
```

---

### Template D — Lowest Common Ancestor (BST-agnostic)

```
fn lca(node, p, q):
    if not node or node == p or node == q:
        return node
    left  = lca(node.left,  p, q)
    right = lca(node.right, p, q)
    if left and right: return node   // p and q are in different subtrees
    return left or right             // both in same subtree
```

---

### Template E — Path Sum II (all root-to-leaf paths)

```
result = []

fn dfs(node, path, remaining):
    if not node: return
    path.append(node.val)
    remaining -= node.val

    if not node.left and not node.right and remaining == 0:
        result.append(list(path))   // found valid path

    dfs(node.left,  path, remaining)
    dfs(node.right, path, remaining)
    path.pop()   // backtrack

dfs(root, [], target_sum)
return result
```

---

### Template F — Iterative Preorder DFS (explicit stack)

```
if not root: return []
stack = [root]
result = []

while stack:
    node = stack.pop()
    result.append(node.val)
    if node.right: stack.append(node.right)   // right first so left pops first
    if node.left:  stack.append(node.left)

return result
```

---

### Classic Problems

1. Maximum Depth of Binary Tree — LC 104
2. Diameter of Binary Tree — LC 543
3. Binary Tree Maximum Path Sum — LC 124
4. Lowest Common Ancestor of BST — LC 235
5. Lowest Common Ancestor of Binary Tree — LC 236
6. Path Sum — LC 112
7. Path Sum II — LC 113
8. Sum Root to Leaf Numbers — LC 129
9. Invert Binary Tree — LC 226
10. Symmetric Tree — LC 101
11. Same Tree — LC 100
12. Flatten Binary Tree to Linked List — LC 114
13. Count Univalue Subtrees — LC 250
14. House Robber III — LC 337

### Common Mistakes

- Not handling null nodes in base case
- Forgetting to backtrack (pop from path) in path-collection problems
- Confusing diameter (uses both branches) with depth (uses one branch)

---

---

## Problems in This Folder

| Problem | File |
|---------|------|
| Binary Tree Max Path Sum | `binary_tree_max_path_sum.rs` |
| Diameter Of Binary Tree | `diameter_of_binary_tree.rs` |
| Invert Binary Tree | `invert_binary_tree.rs` |
| Lowest Common Ancestor | `lowest_common_ancestor.rs` |
| Max Depth | `max_depth.rs` |
| Path Sum | `path_sum.rs` |
| Path Sum Ii | `path_sum_ii.rs` |
| Serialize Deserialize Binary Tree | `serialize_deserialize_binary_tree.rs` |
