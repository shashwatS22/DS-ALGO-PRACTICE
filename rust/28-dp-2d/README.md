# Dp

---

### Concept
State is a pair (i, j) — typically two indices into two sequences, or row/column in a grid. Common patterns: string alignment (LCS, edit distance) and grid pathfinding.

---

### Template — Longest Common Subsequence (LCS)

```
m, n = len(s1), len(s2)
dp = [[0]*(n+1) for _ in range(m+1)]

for i in 1..=m:
    for j in 1..=n:
        if s1[i-1] == s2[j-1]:
            dp[i][j] = dp[i-1][j-1] + 1
        else:
            dp[i][j] = max(dp[i-1][j], dp[i][j-1])

return dp[m][n]
```

---

### Template — Edit Distance

```
m, n = len(word1), len(word2)
dp = [[0]*(n+1) for _ in range(m+1)]

// Base cases: transform to/from empty string
for i in range(m+1): dp[i][0] = i
for j in range(n+1): dp[0][j] = j

for i in 1..=m:
    for j in 1..=n:
        if word1[i-1] == word2[j-1]:
            dp[i][j] = dp[i-1][j-1]
        else:
            dp[i][j] = 1 + min(dp[i-1][j],    // delete from word1
                                dp[i][j-1],    // insert into word1
                                dp[i-1][j-1])  // replace

return dp[m][n]
```

---

### Template — Minimum Path Sum (Grid)

```
dp[i][j] = grid[i][j] + min(dp[i-1][j], dp[i][j-1])

// Base cases:
dp[0][0] = grid[0][0]
dp[i][0] = dp[i-1][0] + grid[i][0]
dp[0][j] = dp[0][j-1] + grid[0][j]
```

---

### Classic Problems

1. Longest Common Subsequence — LC 1143
2. Edit Distance — LC 72
3. Unique Paths — LC 62
4. Unique Paths II (with obstacles) — LC 63
5. Minimum Path Sum — LC 64
6. Regular Expression Matching — LC 10
7. Wildcard Matching — LC 44
8. Interleaving String — LC 97
9. Distinct Subsequences — LC 115
10. Maximal Square — LC 221
11. Longest Palindromic Subsequence — LC 516

---

---

## Problems in This Folder

| Problem | File |
|---------|------|
| Distinct Subsequences | `distinct_subsequences.rs` |
| Edit Distance | `edit_distance.rs` |
| Interleaving String | `interleaving_string.rs` |
| Longest Common Subsequence | `longest_common_subsequence.rs` |
| Maximal Square | `maximal_square.rs` |
| Minimum Path Sum | `minimum_path_sum.rs` |
| Unique Paths | `unique_paths.rs` |
