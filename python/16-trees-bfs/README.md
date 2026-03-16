# Trees Bfs

---

### Concept
Process nodes level by level using a queue. Track level size to separate levels. BFS finds the shortest path in unweighted trees.

---

### Template — Level Order with Level Separation

```
if not root: return []
queue = deque([root])
result = []

while queue:
    level_size = len(queue)
    level = []

    for _ in range(level_size):
        node = queue.popleft()
        level.append(node.val)
        if node.left:  queue.append(node.left)
        if node.right: queue.append(node.right)

    result.append(level)

return result
```

---

### Classic Problems

1. Binary Tree Level Order Traversal — LC 102
2. Binary Tree Zigzag Level Order — LC 103
3. Binary Tree Right Side View — LC 199
4. Average of Levels in Binary Tree — LC 637
5. Maximum Width of Binary Tree — LC 662
6. Find Largest Value in Each Row — LC 515
7. Minimum Depth of Binary Tree — LC 111
8. Populating Next Right Pointers — LC 116 / 117

---

---

## Problems in This Folder

| Problem | File |
|---------|------|
| Average Of Levels | `average_of_levels.py` |
| Level Order Traversal | `level_order_traversal.py` |
| Minimum Depth | `minimum_depth.py` |
| Populate Next Right | `populate_next_right.py` |
| Right Side View | `right_side_view.py` |
| Zigzag Level Order | `zigzag_level_order.py` |
