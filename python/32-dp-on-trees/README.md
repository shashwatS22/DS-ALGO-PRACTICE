# Dp On Trees

---

### Concept
Tree DP defines state at each node, aggregates from children, and returns upward. Common pattern: each subtree returns a value that contributes to the parent's decision.

### When to Use
- House Robber on a tree (no two adjacent nodes selected)
- Maximum independent set on tree
- Tree diameter (longest path in tree)
- DP where decisions at a node depend on subtree structure

---

### Template — House Robber III

```
fn dp(node) -> (with_node, without_node):
    if not node: return (0, 0)

    l_with, l_without = dp(node.left)
    r_with, r_without = dp(node.right)

    // Take this node: can't take children
    with_node    = node.val + l_without + r_without

    // Skip this node: children can be taken or not
    without_node = max(l_with, l_without) + max(r_with, r_without)

    return (with_node, without_node)

return max(dp(root))
```

---

### Classic Problems

1. House Robber III — LC 337
2. Binary Tree Maximum Path Sum — LC 124
3. Diameter of Binary Tree — LC 543
4. Distribute Coins in Binary Tree — LC 979
5. Count Good Nodes in Binary Tree — LC 1448
6. Maximum Product of Splitted Binary Tree — LC 1339

---

---

## Problems in This Folder

| Problem | File |
|---------|------|
| Binary Tree Max Path Sum | `binary_tree_max_path_sum.py` |
| Diameter Of Binary Tree | `diameter_of_binary_tree.py` |
| Distribute Coins | `distribute_coins.py` |
| House Robber Iii | `house_robber_iii.py` |
| Max Product Splitted Tree | `max_product_splitted_tree.py` |
