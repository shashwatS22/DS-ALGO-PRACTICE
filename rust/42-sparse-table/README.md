# Sparse Table

---

### Concept
Preprocesses an array in O(n log n) to answer range minimum (or maximum) queries in **O(1)**. Works only for **idempotent** operations (min, max, GCD) — not for sum. Can't handle updates.

### When to Use
- Static array with many range min/max/GCD queries
- No updates needed
- Need O(1) per query

---

### Template

```
LOG = 20
sparse = [[0]*n for _ in range(LOG)]
sparse[0] = arr[:]

log2 = [0] * (n + 1)
for i in range(2, n+1): log2[i] = log2[i//2] + 1

for j in range(1, LOG):
    for i in range(n - (1 << j) + 1):
        sparse[j][i] = min(sparse[j-1][i], sparse[j-1][i + (1 << (j-1))])

def query_min(l, r):
    k = log2[r - l + 1]
    return min(sparse[k][l], sparse[k][r - (1 << k) + 1])
```

---

### Classic Problems

1. Range Minimum Query (RMQ) — foundational
2. Lowest Common Ancestor with Sparse Table
3. Sliding Window Maximum (alternative to deque)

---

---

## Problems in This Folder

| Problem | File |
|---------|------|
| Range Maximum Query | `range_maximum_query.rs` |
| Range Minimum Query | `range_minimum_query.rs` |
| Sliding Window Maximum Rmq | `sliding_window_maximum_rmq.rs` |
