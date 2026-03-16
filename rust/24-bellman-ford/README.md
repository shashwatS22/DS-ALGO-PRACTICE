# Bellman Ford

---

### Concept
Finds shortest paths from a source even with **negative edge weights**. Relaxes all edges V-1 times. If a V-th relaxation is possible, a negative cycle exists.

### When to Use
- Graph has negative edge weights
- Need to detect negative cycles
- K-step shortest path (run K iterations instead of V-1)

---

### Template

```
dist = [INF] * n
dist[src] = 0

for _ in range(n - 1):
    for u, v, weight in edges:
        if dist[u] != INF and dist[u] + weight < dist[v]:
            dist[v] = dist[u] + weight

// Check for negative cycle
for u, v, weight in edges:
    if dist[u] + weight < dist[v]:
        // negative cycle exists

return dist
```

---

### Complexity

| Step | Time | Space |
|---|---|---|
| Standard | O(VE) | O(V) |
| K-step restricted | O(KE) | O(V) |

---

### Classic Problems

1. Cheapest Flights Within K Stops — LC 787 (K-step Bellman-Ford)
2. Minimum Cost to Reach Destination (negative weights)
3. Find Negative Cycle

---

---

## Problems in This Folder

| Problem | File |
|---------|------|
| Cheapest Flights K Stops | `cheapest_flights_k_stops.rs` |
| Min Cost City Negative Weights | `min_cost_city_negative_weights.rs` |
| Network Delay Time | `network_delay_time.rs` |
| Path With Minimum Effort | `path_with_minimum_effort.rs` |
