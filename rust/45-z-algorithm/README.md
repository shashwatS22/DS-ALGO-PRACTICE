# Z Algorithm

---

### Concept
The Z-array for a string S has `Z[i]` = length of the longest substring starting at i that is also a prefix of S. Build in O(n). Useful for pattern matching: concatenate pattern + "$" + text, then Z-values ≥ |pattern| in the text portion indicate a match.

---

### Template

```
fn z_function(s):
    n = len(s)
    z = [0] * n
    z[0] = n
    l, r = 0, 0

    for i in range(1, n):
        if i < r:
            z[i] = min(r - i, z[i - l])
        while i + z[i] < n and s[z[i]] == s[i + z[i]]:
            z[i]++
        if i + z[i] > r:
            l, r = i, i + z[i]

    return z

fn pattern_match(text, pattern):
    combined = pattern + "$" + text
    z = z_function(combined)
    m = len(pattern)
    return [i - m - 1 for i in range(m+1, len(combined)) if z[i] >= m]
```

---

### Classic Problems

1. Find pattern occurrences in text
2. Shortest Palindrome — LC 214
3. Longest Substring that Occurs k Times

---

---

## Problems in This Folder

| Problem | File |
|---------|------|
| Pattern Occurrences | `pattern_occurrences.rs` |
| Repeated Substring Pattern | `repeated_substring_pattern.rs` |
| Shortest Palindrome | `shortest_palindrome.rs` |
| Str Str | `str_str.rs` |
