# Queue Deque

---

### Concept
Queue is FIFO. Used for BFS, level-order traversal, and any process-in-order task. A deque (double-ended queue) allows O(1) operations at both ends, unlocking the monotonic deque pattern.

### When to Use
- BFS on graphs and trees (shortest path, level order)
- Processing events in order
- Implementing sliding window max/min (with deque)
- Round-robin task scheduling

---

### BFS Template (Graph)

```
from collections import deque

visited = {start}
queue = deque([(start, 0)])   // (node, distance)

while queue:
    node, dist = queue.popleft()

    if node == target:
        return dist

    for neighbor in graph[node]:
        if neighbor not in visited:
            visited.add(neighbor)
            queue.append((neighbor, dist + 1))

return -1   // not found
```

---

### BFS Template (Grid — 4 directions)

```
directions = [(0,1),(0,-1),(1,0),(-1,0)]
visited = set()
queue = deque([(start_r, start_c, 0)])
visited.add((start_r, start_c))

while queue:
    r, c, dist = queue.popleft()

    if (r, c) == target:
        return dist

    for dr, dc in directions:
        nr, nc = r + dr, c + dc
        if 0 <= nr < rows and 0 <= nc < cols and (nr, nc) not in visited:
            visited.add((nr, nc))
            queue.append((nr, nc, dist + 1))

return -1
```

---

### Level-Order Tree Traversal

```
if not root: return []
result = []
queue = deque([root])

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
3. Rotting Oranges — LC 994
4. Walls and Gates — LC 286
5. Shortest Path in Binary Matrix — LC 1091
6. Open the Lock — LC 752
7. Word Ladder — LC 127
8. Design Circular Queue — LC 622

---

---

## Problems in This Folder

| Problem | File |
|---------|------|
| Design Circular Queue | `design_circular_queue.rs` |
| Level Order Traversal | `level_order_traversal.rs` |
| Open The Lock | `open_the_lock.rs` |
| Rotting Oranges | `rotting_oranges.rs` |
| Shortest Path Binary Matrix | `shortest_path_binary_matrix.rs` |
| Word Ladder | `word_ladder.rs` |
