# Rabin Karp

---

### Concept
Compute a hash of the pattern, then slide a window over the text, maintaining the hash in O(1) per step using rolling (add new character, remove old). Compare hashes first — only do full string comparison on hash match (to handle collisions).

### When to Use
- Multiple pattern search
- Find duplicate substrings
- Longest repeated substring
- Plagiarism detection concept

---

### Template

```
BASE = 31       // or 29, 31, 37
MOD  = 10**9 + 7

fn rabin_karp(text, pattern):
    n, m = len(text), len(pattern)

    // Compute pattern hash and initial window hash
    def hash_str(s):
        h = 0
        for c in s: h = (h * BASE + ord(c) - ord('a') + 1) % MOD
        return h

    p_hash = hash_str(pattern)
    t_hash = hash_str(text[:m])
    power = pow(BASE, m - 1, MOD)

    result = []
    if t_hash == p_hash and text[:m] == pattern:
        result.append(0)

    for i in range(1, n - m + 1):
        // Roll: remove leftmost, add rightmost
        t_hash = (t_hash - (ord(text[i-1]) - ord('a') + 1) * power) % MOD
        t_hash = (t_hash * BASE + ord(text[i+m-1]) - ord('a') + 1) % MOD
        if t_hash == p_hash and text[i:i+m] == pattern:
            result.append(i)

    return result
```

---

### Classic Problems

1. Find All Anagrams in a String — LC 438 (sliding window hash)
2. Longest Duplicate Substring — LC 1044
3. Distinct Echo Substrings — LC 1316
4. Repeated String Match — LC 686

---

---

## Problems in This Folder

| Problem | File |
|---------|------|
| Find All Anagrams | `find_all_anagrams.rs` |
| Longest Duplicate Substring | `longest_duplicate_substring.rs` |
| Repeated String Match | `repeated_string_match.rs` |
