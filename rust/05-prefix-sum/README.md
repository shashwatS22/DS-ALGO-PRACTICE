# Prefix Sum

---

### Concept
A prefix sum array stores cumulative totals: `prefix[i] = arr[0] + arr[1] + ... + arr[i-1]`. This lets you answer any range sum query in O(1) after O(n) preprocessing. The key identity: `sum(l..r) = prefix[r+1] - prefix[l]`.

Extended with a hashmap, you can count subarrays with a specific sum in O(n).

### When to Use
- Multiple range sum / average queries on a static array
- Count subarrays with sum equal to K
- Problems involving cumulative frequencies or running totals
- Balance problems (equal number of 0s and 1s, equal sum partitions)

**Trigger keywords:** "range sum", "subarray sum equals K", "running total", "cumulative"

---

### Template A — 1D Prefix Sum Array

```
prefix = array of size n+1, all zeros
for i in 0..n:
    prefix[i+1] = prefix[i] + arr[i]

// Query: sum of arr[l..r] inclusive
range_sum(l, r) = prefix[r+1] - prefix[l]
```

---

### Template B — Subarray Sum Equals K (Hashmap)

Key insight: `sum(l..r) == k` iff `prefix[r+1] - prefix[l] == k` iff `prefix[l] == prefix[r+1] - k`. Count how many times each prefix sum has appeared.

```
count = 0
prefix_sum = 0
seen = {0: 1}   // empty prefix has sum 0, seen once

for x in arr:
    prefix_sum += x
    need = prefix_sum - k
    count += seen.get(need, 0)
    seen[prefix_sum] = seen.get(prefix_sum, 0) + 1

return count
```

---

### Template C — 2D Prefix Sum

```
// Build (1-indexed for cleaner code)
p = (rows+1) × (cols+1) matrix of zeros

for i in 1..=rows:
    for j in 1..=cols:
        p[i][j] = arr[i-1][j-1]
                + p[i-1][j]
                + p[i][j-1]
                - p[i-1][j-1]

// Query: sum of rectangle from (r1,c1) to (r2,c2) inclusive (1-indexed)
query(r1, c1, r2, c2) = p[r2][c2]
                       - p[r1-1][c2]
                       - p[r2][c1-1]
                       + p[r1-1][c1-1]
```

---

### Template D — Subarray with Equal 0s and 1s (transform to prefix sum)

Replace `0` with `-1`. Now "equal 0s and 1s" means subarray sum == 0. Use subarray sum == K template.

```
// Also works for: longest subarray with equal 0s and 1s
seen = {0: -1}   // prefix_sum -> first index
max_len = 0
prefix_sum = 0

for i, x in enumerate(arr):
    prefix_sum += 1 if x == 1 else -1
    if prefix_sum in seen:
        max_len = max(max_len, i - seen[prefix_sum])
    else:
        seen[prefix_sum] = i

return max_len
```

---

### Complexity

| Problem | Time | Space |
|---|---|---|
| Build prefix sum | O(n) | O(n) |
| Range query after build | O(1) | O(1) |
| Count subarrays sum == K | O(n) | O(n) |
| 2D range query | O(mn) build + O(1) query | O(mn) |

---

### Classic Problems

1. Range Sum Query Immutable — LC 303
2. Range Sum Query 2D — LC 304
3. Subarray Sum Equals K — LC 560
4. Contiguous Array (equal 0s and 1s) — LC 525
5. Product of Array Except Self — LC 238
6. Find Pivot Index — LC 724
7. Subarray Sums Divisible by K — LC 974
8. Number of Submatrices That Sum to Target — LC 1074
9. Count Number of Bad Pairs — LC 2364
10. Minimum Operations to Reduce X to Zero — LC 1658

### Common Mistakes

- Off-by-one: `prefix[r+1] - prefix[l]` not `prefix[r] - prefix[l]`
- Forgetting to seed hashmap with `{0: 1}` for the empty prefix
- In 2D: not using 1-indexed offset, leading to out-of-bounds

---


### Dry Run: Subarray Sum Equals K

**Input:** `nums = [1, 2, 3]`, `k = 3`

| i | x | prefix_sum | need=prefix-k | seen | count |
|---|---|------------|---------------|------|-------|
| 0 | 1 | 1 | -2 | {0:1}→{0:1,1:1} | 0 |
| 1 | 2 | 3 | 0 | {0:1,1:1}→{0:1,1:1,3:1} | 1 |
| 2 | 3 | 6 | 3 | ... | 2 |

**Result:** 2 (subarrays [1,2] and [3])


---

## Problems in This Folder

| Problem | File |
|---------|------|
| Contiguous Array | `contiguous_array.rs` |
| Find Pivot Index | `find_pivot_index.rs` |
| Num Submatrix Sum Target | `num_submatrix_sum_target.rs` |
| Product Except Self | `product_except_self.rs` |
| Range Sum Query | `range_sum_query.rs` |
| Range Sum Query 2D | `range_sum_query_2d.rs` |
| Subarray Sum Equals K | `subarray_sum_equals_k.rs` |
| Subarray Sums Divisible By K | `subarray_sums_divisible_by_k.rs` |
