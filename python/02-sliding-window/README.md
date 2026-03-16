# Sliding Window

---

### Concept
Maintain a contiguous window over a sequence. Expand the right side to include new elements; shrink the left side when the window violates a constraint. This avoids recomputing overlap across window slides, reducing O(n²) to O(n).

### When to Use
- Subarray/substring with max or min length satisfying a condition
- "At most K distinct", "exactly K", "longest without repeating"
- Fixed-size window sum/max/min/average
- Anagram/permutation search within a string

**Trigger keywords:** "longest subarray/substring", "minimum window", "at most K distinct", "contiguous subarray with sum ≥ X", "permutation in string"

---

### Template A — Fixed-Size Window

```
window_value = compute(arr[0..k])
result = window_value

for i in k..n:
    window_value += arr[i]
    window_value -= arr[i - k]
    result = max/min(result, window_value)

return result
```

**Use for:** Max sum subarray of size K, average of subarrays of size K

---

### Template B — Variable-Size Window (shrink when invalid)

```
left = 0
state = {}  // hashmap, counter, or integer

for right in 0..n:
    // EXPAND: add arr[right] to state
    add(arr[right], state)

    // SHRINK: restore validity
    while window is invalid:
        remove(arr[left], state)
        left++

    // UPDATE: window is now valid
    result = max(result, right - left + 1)  // or count, etc.

return result
```

**Use for:** Longest substring without repeating, minimum window substring, fruit baskets

---

### Template C — Exact K (convert to "at most K" trick)

Some problems ask for subarrays with **exactly K** distinct elements. These are hard to do directly. Convert:

```
exactly(k) = at_most(k) - at_most(k - 1)
```

```
fn at_most(k):
    left = 0
    freq = {}
    result = 0
    for right in 0..n:
        freq[arr[right]]++
        while len(freq) > k:
            freq[arr[left]]--
            if freq[arr[left]] == 0: del freq[arr[left]]
            left++
        result += right - left + 1  // all subarrays ending at right
    return result
```

**Use for:** Subarrays with exactly K distinct integers (LC 992), Binary Subarrays with Sum (LC 930)

---

### Complexity

| Problem | Time | Space |
|---|---|---|
| Max sum window (fixed) | O(n) | O(1) |
| Longest substring no repeat | O(n) | O(charset) |
| Minimum window substring | O(n) | O(charset) |
| Permutation in string | O(n) | O(charset) |
| Count distinct subarrays exactly K | O(n) | O(k) |

---

### Classic Problems

1. Longest Substring Without Repeating Characters — LC 3
2. Minimum Window Substring — LC 76
3. Sliding Window Maximum — LC 239
4. Permutation in String — LC 567
5. Find All Anagrams in a String — LC 438
6. Longest Subarray with Ones After Deletion — LC 1493
7. Fruit Into Baskets — LC 904
8. Longest Repeating Character Replacement — LC 424
9. Subarrays with K Different Integers — LC 992
10. Binary Subarrays With Sum — LC 930
11. Count Number of Nice Subarrays — LC 1248
12. Maximum Points From Cards — LC 1423

### Common Mistakes

- Using fixed template for variable problems
- Updating result before the window is valid
- Off-by-one on window size: `right - left + 1` not `right - left`
- Forgetting to fully restore state when shrinking (decrement, delete if zero)

---


### Dry Run: Longest Substring Without Repeating Characters

**Input:** `s = "abcabcbb"`

| right | char | window | seen | max_len |
|-------|------|--------|------|---------|
| 0 | a | "a" | {a} | 1 |
| 1 | b | "ab" | {a,b} | 2 |
| 2 | c | "abc" | {a,b,c} | 3 |
| 3 | a | shrink to "bca" | {b,c,a} | 3 |
| 4 | b | shrink to "cab" | {c,a,b} | 3 |
| 5 | c | shrink to "abc" | {a,b,c} | 3 |
| 6 | b | shrink to "cb" | {c,b} | 3 |
| 7 | b | shrink to "b" | {b} | 3 |

**Result:** 3


---

## Problems in This Folder

| Problem | File |
|---------|------|
| Find All Anagrams | `find_all_anagrams.py` |
| Fruit Into Baskets | `fruit_into_baskets.py` |
| Longest Repeating Character Replacement | `longest_repeating_character_replacement.py` |
| Longest Substring No Repeat | `longest_substring_no_repeat.py` |
| Maximum Average Subarray I | `maximum_average_subarray_i.py` |
| Minimum Window Substring | `minimum_window_substring.py` |
| Permutation In String | `permutation_in_string.py` |
| Sliding Window Maximum | `sliding_window_maximum.py` |
| Subarrays K Different Integers | `subarrays_k_different_integers.py` |
