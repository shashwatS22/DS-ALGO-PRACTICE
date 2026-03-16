# Segment Tree

---

### Concept
A binary tree built over an array where each node stores an aggregate value (sum, min, max) of a range. Supports both range queries and point/range updates in O(log n). Essential when the array is mutable and you need repeated range queries.

### When to Use
- Range sum/min/max queries with updates
- Count of elements satisfying a condition in a range
- Range assignment with lazy propagation

---

### Template — Range Sum Segment Tree

```
class SegmentTree:
    def __init__(self, n):
        self.n = n
        self.tree = [0] * (4 * n)

    def build(self, arr, node, l, r):
        if l == r:
            self.tree[node] = arr[l]
            return
        mid = (l + r) // 2
        self.build(arr, 2*node,   l,   mid)
        self.build(arr, 2*node+1, mid+1, r)
        self.tree[node] = self.tree[2*node] + self.tree[2*node+1]

    def update(self, node, l, r, idx, val):
        if l == r:
            self.tree[node] = val
            return
        mid = (l + r) // 2
        if idx <= mid:
            self.update(2*node,   l,   mid, idx, val)
        else:
            self.update(2*node+1, mid+1, r, idx, val)
        self.tree[node] = self.tree[2*node] + self.tree[2*node+1]

    def query(self, node, l, r, ql, qr):
        if ql <= l and r <= qr:
            return self.tree[node]
        if qr < l or r < ql:
            return 0   // identity for sum (INF for min)
        mid = (l + r) // 2
        return (self.query(2*node,   l,   mid, ql, qr) +
                self.query(2*node+1, mid+1, r, ql, qr))
```

---

### Lazy Propagation (Range Update)

Used when updating an entire range instead of a single element. Defer updates until needed.

```
// Extra lazy[] array, size 4*n
// On range update: mark lazy[node] += val, update tree[node]
// On query: push lazy down to children before recursing
```

---

### Complexity

| Operation | Time | Space |
|---|---|---|
| Build | O(n) | O(n) |
| Point update | O(log n) | — |
| Range query | O(log n) | — |
| Range update (lazy) | O(log n) | O(n) extra |

---

### Classic Problems

1. Range Sum Query Mutable — LC 307
2. Count of Smaller Numbers After Self — LC 315
3. Count of Range Sum — LC 327
4. Rectangle Area II — LC 850
5. The Skyline Problem — LC 218
6. Falling Squares — LC 699

---

---

## Problems in This Folder

| Problem | File |
|---------|------|
| Count Range Sum | `count_range_sum.py` |
| Count Smaller After Self | `count_smaller_after_self.py` |
| Falling Squares | `falling_squares.py` |
| Range Sum Query Mutable | `range_sum_query_mutable.py` |
| Skyline Problem | `skyline_problem.py` |
