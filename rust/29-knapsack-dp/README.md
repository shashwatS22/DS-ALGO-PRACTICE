# Knapsack Dp

---

### Concept
A family of DP problems where you must select items subject to a weight/capacity constraint to maximize or count values.

---

### Template A — 0/1 Knapsack (each item used at most once)

```
// dp[i][w] = max value using first i items with capacity w
dp = [[0]*(W+1) for _ in range(n+1)]

for i in 1..=n:
    for w in 0..=W:
        dp[i][w] = dp[i-1][w]   // skip item i
        if weights[i-1] <= w:
            dp[i][w] = max(dp[i][w], dp[i-1][w - weights[i-1]] + values[i-1])

// Space-optimized (iterate w in reverse to avoid using item twice):
dp = [0] * (W + 1)
for i in range(n):
    for w in range(W, weights[i]-1, -1):   // REVERSE
        dp[w] = max(dp[w], dp[w - weights[i]] + values[i])
```

---

### Template B — Unbounded Knapsack (each item used unlimited times)

```
dp = [0] * (W + 1)
for w in 1..=W:
    for i in range(n):
        if weights[i] <= w:
            dp[w] = max(dp[w], dp[w - weights[i]] + values[i])

// Or iterate items outer, amounts inner (FORWARD for unbounded):
for i in range(n):
    for w in range(weights[i], W+1):   // FORWARD
        dp[w] = max(dp[w], dp[w - weights[i]] + values[i])
```

---

### Template C — Subset Sum / Partition Equal Subset

```
// Can we pick a subset that sums to target?
dp = [false] * (target + 1)
dp[0] = true

for num in nums:
    for j in range(target, num-1, -1):   // REVERSE (0/1)
        dp[j] = dp[j] or dp[j - num]

return dp[target]
```

---

### Template D — Count Ways (Coin Change II)

```
dp = [0] * (amount + 1)
dp[0] = 1

for coin in coins:
    for j in range(coin, amount+1):   // FORWARD (unbounded)
        dp[j] += dp[j - coin]

return dp[amount]
```

---

### Classic Problems

1. Partition Equal Subset Sum — LC 416
2. Target Sum — LC 494
3. Last Stone Weight II — LC 1049
4. Coin Change II — LC 518
5. Combination Sum IV — LC 377
6. Ones and Zeroes — LC 474 (2D knapsack)
7. Profitable Schemes — LC 879

### Key Insight — Reverse vs Forward

| Type | Inner Loop Direction | Reason |
|---|---|---|
| 0/1 (use each item once) | Reverse (W → weight) | Prevents using same item twice |
| Unbounded (reuse allowed) | Forward (weight → W) | Allows reusing same item |
| Counting combinations | Forward | Order doesn't matter |
| Counting permutations | Items inside | Order matters |

---

---

## Problems in This Folder

| Problem | File |
|---------|------|
| Coin Change Ii | `coin_change_ii.rs` |
| Last Stone Weight Ii | `last_stone_weight_ii.rs` |
| Ones And Zeroes | `ones_and_zeroes.rs` |
| Partition Equal Subset | `partition_equal_subset.rs` |
| Profitable Schemes | `profitable_schemes.rs` |
| Target Sum | `target_sum.rs` |
