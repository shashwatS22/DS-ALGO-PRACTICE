# Interval Dp

---

### Concept
Problems on contiguous segments of an array where the solution for segment [i, j] depends on solutions for smaller segments. Iterate by increasing length, split at each possible midpoint k.

### When to Use
- Burst balloons (remove elements, score depends on neighbors)
- Matrix chain multiplication (optimal parenthesization)
- Palindrome partitioning (min cuts)
- Strange printer
- Remove boxes

---

### Template

```
n = len(arr)
dp = [[0]*n for _ in range(n)]

// Fill by increasing length
for length in range(2, n+1):
    for i in range(n - length + 1):
        j = i + length - 1

        for k in range(i, j):   // split point
            dp[i][j] = best(dp[i][j],
                            dp[i][k] + dp[k+1][j] + cost(i, k, j))
```

---

### Template — Burst Balloons

```
// Extend with boundary balloons of value 1
nums = [1] + nums + [1]
n = len(nums)
dp = [[0]*n for _ in range(n)]

for length in range(2, n):
    for left in range(0, n-length):
        right = left + length
        for k in range(left+1, right):
            dp[left][right] = max(dp[left][right],
                dp[left][k] + nums[left]*nums[k]*nums[right] + dp[k][right])

return dp[0][n-1]
```

---

### Classic Problems

1. Burst Balloons — LC 312
2. Minimum Cost Tree From Leaf Values — LC 1130
3. Strange Printer — LC 664
4. Remove Boxes — LC 546
5. Palindrome Partitioning II (min cuts) — LC 132
6. Zuma Game — LC 488

---

---

## Problems in This Folder

| Problem | File |
|---------|------|
| Burst Balloons | `burst_balloons.rs` |
| Min Cost Tree Leaf Values | `min_cost_tree_leaf_values.rs` |
| Palindrome Partitioning Ii | `palindrome_partitioning_ii.rs` |
| Strange Printer | `strange_printer.rs` |
