# Bitmask Dp

---

### Concept
Use an integer bitmask to represent subsets. For n items, there are 2ⁿ subsets, each representable as an integer in [0, 2ⁿ). DP over all 2ⁿ subsets. Feasible for n ≤ 20 typically.

### When to Use
- Traveling Salesman Problem (TSP)
- Assign tasks to workers (all must be assigned)
- Cover all requirements with minimum cost
- Count Hamiltonian paths

---

### Template — TSP / Shortest Path Visiting All Nodes

```
n = len(nodes)
INF = float('inf')
dp = [[INF]*n for _ in range(1 << n)]

// Start: at each node, having visited only that node
for i in range(n):
    dp[1 << i][i] = 0   // or dist[start][i]

for mask in range(1 << n):
    for u in range(n):
        if not (mask >> u & 1): continue      // u not in current subset
        if dp[mask][u] == INF: continue

        for v in range(n):
            if mask >> v & 1: continue        // v already visited
            new_mask = mask | (1 << v)
            dp[new_mask][v] = min(dp[new_mask][v], dp[mask][u] + dist[u][v])

return min(dp[(1<<n)-1][i] for i in range(n))
```

---

### Classic Problems

1. Shortest Path Visiting All Nodes — LC 847
2. Minimum Cost to Hire K Workers — LC 857 (subset selection)
3. Maximum AND Sum of Array — LC 2172
4. Distribute Repeating Integers — LC 1655
5. Stickers to Spell Word — LC 691
6. Campus Bikes II — LC 1066

---

---

## Problems in This Folder

| Problem | File |
|---------|------|
| Campus Bikes Ii | `campus_bikes_ii.py` |
| Distribute Repeating Integers | `distribute_repeating_integers.py` |
| Shortest Path Visiting All Nodes | `shortest_path_visiting_all_nodes.py` |
| Stickers To Spell Word | `stickers_to_spell_word.py` |
