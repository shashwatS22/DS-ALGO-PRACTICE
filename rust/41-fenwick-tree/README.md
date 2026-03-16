# Fenwick Tree

---

### Concept
A simpler and more cache-friendly alternative to Segment Tree for prefix sum queries with point updates. Each index `i` is responsible for a range of size `i & (-i)` (lowest set bit). Supports prefix query and point update in O(log n).

### When to Use
- Prefix sum queries with point updates
- Frequency table with prefix queries
- Order statistics (rank, count ≤ x)
- Inversion count

---

### Template

```
class BIT:
    def __init__(self, n):
        self.n = n
        self.tree = [0] * (n + 1)   // 1-indexed

    def update(self, i, delta):
        while i <= self.n:
            self.tree[i] += delta
            i += i & (-i)   // move to parent

    def query(self, i):   // prefix sum [1..i]
        total = 0
        while i > 0:
            total += self.tree[i]
            i -= i & (-i)   // move to predecessor
        return total

    def range_query(self, l, r):   // sum [l..r]
        return self.query(r) - self.query(l - 1)
```

---

### Complexity

| Operation | Time | Space |
|---|---|---|
| Build | O(n log n) or O(n) | O(n) |
| Point update | O(log n) | — |
| Prefix query | O(log n) | — |

---

### Classic Problems

1. Count of Smaller Numbers After Self — LC 315
2. Reverse Pairs — LC 493
3. Range Sum Query Mutable — LC 307
4. Count of Range Sum — LC 327
5. Global and Local Inversions — LC 775

---

---

## Problems in This Folder

| Problem | File |
|---------|------|
| Count Smaller After Self | `count_smaller_after_self.rs` |
| Range Sum Query Mutable | `range_sum_query_mutable.rs` |
| Reverse Pairs | `reverse_pairs.rs` |
