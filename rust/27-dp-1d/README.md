# Dp

---

### Concept
Store solutions to overlapping subproblems so they're computed only once. 1D DP means the state is a single index (position, index, value). Most 1D DP transitions only look back 1–2 positions (O(1) space optimization possible).

### The DP Framework

1. **Define** `dp[i]` — what does it represent?
2. **Transition** — how does `dp[i]` depend on earlier states?
3. **Base cases** — smallest known values
4. **Answer** — `dp[n]` or aggregate of all `dp[i]`

---

### Template — House Robber (max non-adjacent sum)

```
if not nums: return 0
if len(nums) == 1: return nums[0]

dp = [0] * n
dp[0] = nums[0]
dp[1] = max(nums[0], nums[1])

for i in 2..n:
    dp[i] = max(dp[i-1], dp[i-2] + nums[i])

return dp[n-1]

// Space-optimized:
prev2, prev1 = nums[0], max(nums[0], nums[1])
for i in 2..n:
    curr = max(prev1, prev2 + nums[i])
    prev2, prev1 = prev1, curr
return prev1
```

---

### Template — Longest Increasing Subsequence (LIS)

**O(n²) DP:**

```
dp = [1] * n   // dp[i] = LIS ending at index i

for i in 1..n:
    for j in 0..i:
        if nums[j] < nums[i]:
            dp[i] = max(dp[i], dp[j] + 1)

return max(dp)
```

**O(n log n) with patience sorting / binary search:**

```
tails = []   // tails[i] = smallest tail of all increasing subsequences of length i+1

for x in nums:
    pos = bisect_left(tails, x)   // find insertion position
    if pos == len(tails):
        tails.append(x)
    else:
        tails[pos] = x   // replace to keep tails as small as possible

return len(tails)
```

---

### Template — Coin Change (min coins)

```
dp = [INF] * (amount + 1)
dp[0] = 0

for i in 1..=amount:
    for coin in coins:
        if coin <= i and dp[i - coin] != INF:
            dp[i] = min(dp[i], dp[i - coin] + 1)

return dp[amount] if dp[amount] != INF else -1
```

---

### Template — Decode Ways (count ways to decode digit string)

```
n = len(s)
dp = [0] * (n + 1)
dp[0] = 1
dp[1] = 0 if s[0] == '0' else 1

for i in 2..=n:
    one_digit = int(s[i-1])
    two_digit = int(s[i-2:i])

    if 1 <= one_digit <= 9:
        dp[i] += dp[i-1]
    if 10 <= two_digit <= 26:
        dp[i] += dp[i-2]

return dp[n]
```

---

### Classic Problems

1. Climbing Stairs — LC 70
2. House Robber — LC 198
3. House Robber II (circular) — LC 213
4. Longest Increasing Subsequence — LC 300
5. Coin Change — LC 322
6. Coin Change II (number of ways) — LC 518
7. Decode Ways — LC 91
8. Jump Game — LC 55
9. Jump Game II — LC 45
10. Word Break — LC 139
11. Perfect Squares — LC 279
12. Min Cost Climbing Stairs — LC 746
13. Integer Break — LC 343
14. Arithmetic Slices — LC 413

---


### Dry Run: Climbing Stairs (DP 1D)

**Input:** `n = 4`

| i | dp[i] | Formula |
|---|-------|---------|
| 0 | 1 | base |
| 1 | 1 | base |
| 2 | 2 | dp[1]+dp[0] |
| 3 | 3 | dp[2]+dp[1] |
| 4 | 5 | dp[3]+dp[2] |

**Result:** 5 ways


---

## Problems in This Folder

| Problem | File |
|---------|------|
| Climbing Stairs | `climbing_stairs.rs` |
| Coin Change | `coin_change.rs` |
| Decode Ways | `decode_ways.rs` |
| House Robber | `house_robber.rs` |
| House Robber Ii | `house_robber_ii.rs` |
| Jump Game Ii | `jump_game_ii.rs` |
| Longest Increasing Subsequence | `longest_increasing_subsequence.rs` |
| Min Cost Climbing Stairs | `min_cost_climbing_stairs.rs` |
| Perfect Squares | `perfect_squares.rs` |
| Word Break | `word_break.rs` |
