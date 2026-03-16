# Mst

---

### Concept
An MST connects all nodes with minimum total edge weight and no cycles. Two classic algorithms: **Kruskal** (sort edges, greedily add if no cycle via Union-Find) and **Prim** (grow tree from a seed using a min-heap).

---

### Template — Kruskal's

```
sort edges by weight ascending
uf = UnionFind(n)
mst_cost = 0
mst_edges = 0

for weight, u, v in sorted_edges:
    if uf.union(u, v):   // no cycle
        mst_cost += weight
        mst_edges++
    if mst_edges == n - 1: break

return mst_cost if mst_edges == n-1 else -1  // -1 if disconnected
```

---

### Template — Prim's

```
visited = set()
heap = [(0, 0)]   // (weight, node), start from node 0
total = 0

while heap and len(visited) < n:
    w, u = heapq.heappop(heap)
    if u in visited: continue
    visited.add(u)
    total += w
    for v, weight in graph[u]:
        if v not in visited:
            heapq.heappush(heap, (weight, v))

return total if len(visited) == n else -1
```

---

### Complexity

| Algorithm | Time | Space |
|---|---|---|
| Kruskal | O(E log E) | O(V) |
| Prim (binary heap) | O(E log V) | O(V + E) |

---

### Classic Problems

1. Min Cost to Connect All Points — LC 1584
2. Optimize Water Distribution in Village — LC 1168
3. Minimum Spanning Tree (generic)

---

---

## Problems in This Folder

| Problem | File |
|---------|------|
| Connecting Cities | `connecting_cities.py` |
| Kruskal Mst | `kruskal_mst.py` |
| Min Cost Connect Points | `min_cost_connect_points.py` |
| Optimize Water Distribution | `optimize_water_distribution.py` |
