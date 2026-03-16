# Floyd Warshall

---

### Concept
Computes **all-pairs shortest paths** in O(V³). Dynamic programming: `dist[i][j]` via intermediate node k is `dist[i][k] + dist[k][j]`. Try all intermediate nodes.

### When to Use
- All-pairs shortest path needed
- Small graph (V ≤ 500 typically)
- Finding transitive closure

---

### Template

```
dist = [[INF]*n for _ in range(n)]
for i in range(n): dist[i][i] = 0
for u, v, w in edges: dist[u][v] = w

for k in range(n):
    for i in range(n):
        for j in range(n):
            if dist[i][k] + dist[k][j] < dist[i][j]:
                dist[i][j] = dist[i][k] + dist[k][j]
```

---

### Classic Problems

1. Find the City With Smallest Number of Neighbors — LC 1334
2. Network Connectivity (transitive closure)
3. Evaluate Division (ratios as edge weights) — LC 399

---

---

## Problems in This Folder

| Problem | File |
|---------|------|
| All Pairs Shortest Path Negative | `all_pairs_shortest_path_negative.rs` |
| Evaluate Division | `evaluate_division.rs` |
| Find City Smallest Neighbors | `find_city_smallest_neighbors.rs` |
| Network Delay Time | `network_delay_time.rs` |
