# Manacher

---

### Concept
Finds the longest palindromic substring in **O(n)** by exploiting symmetry. Maintains a "mirror" of previously computed palindrome radii to avoid recomputation. Works on the transformed string `#a#b#a#` to handle both odd and even palindromes uniformly.

---

### Template

```
fn manacher(s):
    // Transform: insert '#' between characters
    t = '#' + '#'.join(s) + '#'
    n = len(t)
    p = [0] * n     // p[i] = radius of palindrome centered at i
    center = right = 0

    for i in range(n):
        mirror = 2 * center - i   // mirror of i around center

        if i < right:
            p[i] = min(right - i, p[mirror])

        // Expand around i
        while (i + p[i] + 1 < n and
               i - p[i] - 1 >= 0 and
               t[i + p[i] + 1] == t[i - p[i] - 1]):
            p[i]++

        if i + p[i] > right:
            center, right = i, i + p[i]

    // Longest palindrome
    max_len, center_idx = max((p[i], i) for i in range(n))
    start = (center_idx - max_len) // 2
    return s[start : start + max_len]
```

---

### Classic Problems

1. Longest Palindromic Substring — LC 5
2. Palindromic Substrings (count all) — LC 647
3. Minimum Insertions to Make String Palindrome — LC 1312

---

---

## Problems in This Folder

| Problem | File |
|---------|------|
| Longest Palindromic Substring | `longest_palindromic_substring.rs` |
| Min Insertions Palindrome | `min_insertions_palindrome.rs` |
| Palindromic Substrings | `palindromic_substrings.rs` |
