# Union Find

---

### Concept
Maintains a collection of disjoint sets. Supports two operations efficiently: `find(x)` returns the representative of x's set, and `union(x, y)` merges two sets. With **path compression** and **union by rank**, each operation is O(α(n)) — effectively O(1).

### When to Use
- Dynamic connectivity queries ("are x and y connected?")
- Number of connected components
- Detecting cycles in undirected graphs
- Minimum spanning tree (Kruskal's)
- Redundant connections

---

### Template — Full Implementation

```
class UnionFind:
    def __init__(self, n):
        self.parent = list(range(n))
        self.rank   = [0] * n
        self.count  = n   // number of components

    def find(self, x):
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])   // path compression
        return self.parent[x]

    def union(self, x, y):
        px, py = self.find(x), self.find(y)
        if px == py: return false   // already connected

        // Union by rank
        if self.rank[px] < self.rank[py]:
            px, py = py, px
        self.parent[py] = px
        if self.rank[px] == self.rank[py]:
            self.rank[px]++

        self.count--
        return true

    def connected(self, x, y):
        return self.find(x) == self.find(y)
```

---

### Classic Problems

1. Number of Connected Components — LC 323
2. Graph Valid Tree — LC 261
3. Redundant Connection — LC 684
4. Accounts Merge — LC 721
5. Number of Islands (Union-Find variant) — LC 200
6. Most Stones Removed with Same Row or Column — LC 947
7. Satisfiability of Equality Equations — LC 990
8. Swim in Rising Water — LC 778

---

---

## Problems in This Folder

| Problem | File |
|---------|------|
| Accounts Merge | `accounts_merge.py` |
| Equations Possible | `equations_possible.py` |
| Most Stones Removed | `most_stones_removed.py` |
| Number Of Connected Components | `number_of_connected_components.py` |
| Redundant Connection | `redundant_connection.py` |
| Swim In Rising Water | `swim_in_rising_water.py` |
