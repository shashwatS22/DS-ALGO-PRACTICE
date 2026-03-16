# Graphs Dfs

---

### Concept
DFS explores as deep as possible before backtracking. Used for connectivity, cycle detection, path existence, and strongly connected components.

### When to Use
- Count connected components
- Detect cycles in directed or undirected graphs
- Check if path exists
- Find all paths
- Strongly connected components (Tarjan / Kosaraju)
- Flood fill

---

### Template — Cycle Detection in Directed Graph

Track three states per node: unvisited (0), in current path (1), done (2).

```
state = [0] * n   // 0=unvisited, 1=in-stack, 2=done

fn has_cycle(node):
    state[node] = 1   // mark in current path

    for neighbor in graph[node]:
        if state[neighbor] == 1: return true    // back edge = cycle
        if state[neighbor] == 0:
            if has_cycle(neighbor): return true

    state[node] = 2   // done
    return false

return any(has_cycle(i) for i in 0..n if state[i] == 0)
```

---

### Template — Number of Connected Components (Undirected)

```
visited = set()
count = 0

fn dfs(node):
    visited.add(node)
    for neighbor in graph[node]:
        if neighbor not in visited:
            dfs(neighbor)

for node in all_nodes:
    if node not in visited:
        dfs(node)
        count++

return count
```

---

### Classic Problems

1. Number of Islands — LC 200
2. Course Schedule (cycle detection) — LC 207
3. Clone Graph — LC 133
4. Number of Connected Components — LC 323
5. Graph Valid Tree — LC 261
6. Surrounded Regions — LC 130
7. Pacific Atlantic Water Flow — LC 417
8. Reconstruct Itinerary — LC 332
9. Critical Connections in Network — LC 1192 (Tarjan)
10. Accounts Merge — LC 721

---

---

## Problems in This Folder

| Problem | File |
|---------|------|
| Accounts Merge | `accounts_merge.py` |
| Clone Graph | `clone_graph.py` |
| Course Schedule | `course_schedule.py` |
| Critical Connections | `critical_connections.py` |
| Number Of Connected Components | `number_of_connected_components.py` |
| Number Of Islands | `number_of_islands.py` |
| Reconstruct Itinerary | `reconstruct_itinerary.py` |
| Surrounded Regions | `surrounded_regions.py` |
