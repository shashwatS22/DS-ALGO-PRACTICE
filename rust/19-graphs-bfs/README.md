# Graphs Bfs

---

### Concept
BFS explores all nodes at distance 1, then all at distance 2, etc. Guarantees **shortest path** in unweighted graphs. Use a visited set to prevent revisiting.

### When to Use
- Shortest path in unweighted graph or grid
- All nodes reachable within K hops
- Multi-source BFS (start from multiple sources simultaneously)
- Bipartite graph check

---

### Template — Multi-Source BFS

Start BFS from multiple sources simultaneously — useful when you want distance from any source.

```
queue = deque()
visited = set()

for source in sources:
    queue.append((source, 0))
    visited.add(source)

while queue:
    node, dist = queue.popleft()
    process(node, dist)

    for neighbor in graph[node]:
        if neighbor not in visited:
            visited.add(neighbor)
            queue.append((neighbor, dist + 1))
```

---

### Classic Problems

1. Number of Islands — LC 200
2. Rotting Oranges (multi-source) — LC 994
3. Walls and Gates — LC 286
4. Word Ladder — LC 127
5. Shortest Path in Binary Matrix — LC 1091
6. Pacific Atlantic Water Flow — LC 417
7. Clone Graph — LC 133
8. Is Graph Bipartite? — LC 785
9. Minimum Genetic Mutation — LC 433
10. Snakes and Ladders — LC 909

---

---

## Problems in This Folder

| Problem | File |
|---------|------|
| Clone Graph | `clone_graph.rs` |
| Is Bipartite | `is_bipartite.rs` |
| Min Genetic Mutation | `min_genetic_mutation.rs` |
| Number Of Islands | `number_of_islands.rs` |
| Pacific Atlantic Water Flow | `pacific_atlantic_water_flow.rs` |
| Rotting Oranges | `rotting_oranges.rs` |
| Walls And Gates | `walls_and_gates.rs` |
| Word Ladder | `word_ladder.rs` |
