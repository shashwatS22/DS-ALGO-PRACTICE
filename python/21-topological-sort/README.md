# Topological Sort

---

### Concept
An ordering of nodes in a directed acyclic graph (DAG) where every directed edge `u → v` appears with `u` before `v`. If a cycle exists, no topological order is possible.

### When to Use
- Task scheduling with dependencies
- Course prerequisites
- Build order / compilation order
- Any "do A before B" problem

---

### Template A — Kahn's Algorithm (BFS-based)

```
in_degree = [0] * n
graph = defaultdict(list)

for u, v in edges:
    graph[u].append(v)
    in_degree[v]++

queue = deque(node for node in range(n) if in_degree[node] == 0)
order = []

while queue:
    node = queue.popleft()
    order.append(node)

    for neighbor in graph[node]:
        in_degree[neighbor]--
        if in_degree[neighbor] == 0:
            queue.append(neighbor)

// If len(order) == n: valid topological order, no cycle
// Else: cycle exists
return order if len(order) == n else []
```

---

### Template B — DFS-based (reverse post-order)

```
visited = set()
stack = []
has_cycle = false

fn dfs(node, in_stack):
    visited.add(node)
    in_stack.add(node)

    for neighbor in graph[node]:
        if neighbor in in_stack: has_cycle = true; return
        if neighbor not in visited: dfs(neighbor, in_stack)

    in_stack.remove(node)
    stack.append(node)   // add to result on exit

for node in range(n):
    if node not in visited:
        dfs(node, set())

return reversed(stack) if not has_cycle else []
```

---

### Complexity

| Step | Time | Space |
|---|---|---|
| Build graph + in-degree | O(V + E) | O(V + E) |
| Kahn's BFS | O(V + E) | O(V) |
| DFS post-order | O(V + E) | O(V) |

---

### Classic Problems

1. Course Schedule — LC 207
2. Course Schedule II — LC 210
3. Alien Dictionary — LC 269
4. Sequence Reconstruction — LC 444
5. Minimum Height Trees — LC 310
6. Sort Items by Groups Respecting Dependencies — LC 1203
7. Find All Possible Recipes from Given Supplies — LC 2115

---

---

## Problems in This Folder

| Problem | File |
|---------|------|
| Alien Dictionary | `alien_dictionary.py` |
| Course Schedule | `course_schedule.py` |
| Course Schedule Ii | `course_schedule_ii.py` |
| Find All Recipes | `find_all_recipes.py` |
| Minimum Height Trees | `minimum_height_trees.py` |
| Sort Items By Groups | `sort_items_by_groups.py` |
