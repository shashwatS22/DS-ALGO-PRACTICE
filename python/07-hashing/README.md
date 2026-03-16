# Hashing

---

### Concept
Hash tables provide average O(1) insert, delete, and lookup. The core idea: trade O(n) extra space to avoid a second O(n) scan. "Have I seen this before?" and "What is the frequency of X?" are both O(1) with hashing.

### When to Use
- Frequency counting (character, element, word counts)
- Fast existence checks (has this element appeared?)
- Grouping by a computed key (anagram grouping, isomorphism)
- Two-sum / complement lookups
- Caching in dynamic programming

---

### Template A — Frequency Map

```
freq = {}
for x in arr:
    freq[x] = freq.get(x, 0) + 1

// Most common element:
max_key = max(freq, key=lambda k: freq[k])
```

---

### Template B — Two Sum with HashMap

```
seen = {}   // value -> index

for i, x in enumerate(arr):
    complement = target - x
    if complement in seen:
        return [seen[complement], i]
    seen[x] = i

return []
```

---

### Template C — Group Anagrams

```
groups = {}

for word in words:
    key = tuple(sorted(word))      // sorted characters as key
    // Alternative key: tuple of 26 counts
    groups.setdefault(key, []).append(word)

return list(groups.values())
```

---

### Template D — Longest Consecutive Sequence

```
num_set = set(arr)
max_len = 0

for x in num_set:
    if x - 1 not in num_set:    // only start from sequence beginning
        length = 1
        while x + length in num_set:
            length++
        max_len = max(max_len, length)

return max_len
```

---

### Template E — Check Isomorphism

Two strings are isomorphic if characters can be mapped one-to-one.

```
s_to_t = {}
t_to_s = {}

for cs, ct in zip(s, t):
    if cs in s_to_t and s_to_t[cs] != ct: return false
    if ct in t_to_s and t_to_s[ct] != cs: return false
    s_to_t[cs] = ct
    t_to_s[ct] = cs

return true
```

---

### Complexity

| Operation | Average | Worst |
|---|---|---|
| Insert / lookup / delete | O(1) | O(n) |
| Build frequency map | O(n) | O(n) |
| Two Sum | O(n) | O(n) |
| Group Anagrams | O(n·k log k) | — |
| Longest Consecutive | O(n) | O(n) |

---

### Classic Problems

1. Two Sum — LC 1
2. Group Anagrams — LC 49
3. Longest Consecutive Sequence — LC 128
4. Top K Frequent Elements — LC 347
5. Valid Anagram — LC 242
6. Contains Duplicate — LC 217
7. Contains Duplicate II (within distance k) — LC 219
8. Isomorphic Strings — LC 205
9. Word Pattern — LC 290
10. Find Duplicate File in System — LC 609
11. Subarray Sum Equals K — LC 560 (prefix sum + hash)
12. 4Sum II — LC 454

### Common Mistakes

- Using `[]` instead of `.get(key, default)` which raises KeyError
- Modifying a dict while iterating it
- Forgetting that dict keys must be hashable (can't use list as key; use tuple)

---


### Dry Run: Two Sum with HashMap

**Input:** `nums = [2, 7, 11, 15]`, `target = 9`

| i | x | complement | seen before | Action |
|---|---|------------|-------------|--------|
| 0 | 2 | 7 | {} | seen[2]=0 |
| 1 | 7 | 2 | {2:0} | 2 in seen! Return [0, 1] |

**Result:** [0, 1]


---

## Problems in This Folder

| Problem | File |
|---------|------|
| Contains Duplicate | `contains_duplicate.py` |
| Four Sum Ii | `four_sum_ii.py` |
| Group Anagrams | `group_anagrams.py` |
| Longest Consecutive | `longest_consecutive.py` |
| Top K Frequent | `top_k_frequent.py` |
| Two Sum | `two_sum.py` |
| Valid Anagram | `valid_anagram.py` |
