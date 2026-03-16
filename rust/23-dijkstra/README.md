# Dijkstra

---

### Concept
Finds shortest paths from a source to all other nodes in a graph with **non-negative edge weights**. Uses a min-heap (priority queue) to always expand the currently cheapest node. Each node is processed at most once.

### When to Use
- Shortest path with weighted edges (non-negative weights only)
- Network delay / minimum cost travel
- K shortest paths (with modifications)

---

### Template

```
dist = [INF] * n
dist[src] = 0
heap = [(0, src)]   // (distance, node)

while heap:
    d, u = heapq.heappop(heap)

    if d > dist[u]: continue   // stale entry — skip

    for v, weight in graph[u]:
        if dist[u] + weight < dist[v]:
            dist[v] = dist[u] + weight
            heapq.heappush(heap, (dist[v], v))

return dist
```

---

### Complexity

| Variant | Time | Space |
|---|---|---|
| Binary heap | O((V + E) log V) | O(V + E) |
| Fibonacci heap | O(E + V log V) | O(V) |

---

### Classic Problems

1. Network Delay Time — LC 743
2. Path with Minimum Effort — LC 1631
3. Cheapest Flights Within K Stops — LC 787
4. Swim in Rising Water — LC 778
5. Find the City With Smallest Number of Neighbors — LC 1334
6. Shortest Path in a Grid with Obstacles Elimination — LC 1293

---

---

## Problems in This Folder

| Problem | File |
|---------|------|
| Cheapest Flights K Stops | `cheapest_flights_k_stops.rs` |
| Find City Smallest Neighbors | `find_city_smallest_neighbors.rs` |
| Min Cost Reach Destination Time | `min_cost_reach_destination_time.rs` |
| Network Delay Time | `network_delay_time.rs` |
| Path With Minimum Effort | `path_with_minimum_effort.rs` |
